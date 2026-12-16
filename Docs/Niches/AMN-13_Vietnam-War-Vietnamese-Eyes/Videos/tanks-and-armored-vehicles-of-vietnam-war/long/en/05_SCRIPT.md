# 05 — Kịch bản Hoàn chỉnh (Full Script — Bản dài 16:9)

<!-- SCHEMA: FULL_SCRIPT_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, LANG, LANG_ROLE, NICHE_NAME, DATE, STATUS -->
- **Video:** The Tanks and Armored Vehicles of the Vietnam War (`tanks-and-armored-vehicles-of-vietnam-war`)
- **Định dạng:** Bản dài 16:9 <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Giọng kể & Nhịp (`ACTIVE_SCRIPT_PROFILE`):** `Profile B: Long 16:9` · *Machines with Character* — *Observation-led Discovery × Natural Amused Storyteller* ([`03_STYLE_GUIDE.md` §4.1](../../../../rules/03_STYLE_GUIDE.md#41-bản-sắc-giọng-đọc-theo-trụ-cột--synthesis-rule) & [`long/03_DIRECTOR_BLUEPRINT.md`](../03_DIRECTOR_BLUEPRINT.md) `v1.1`, `HG-1 LOCKED` [`SRC-634`](../../../../Sources.md)).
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
| **Pass A: Structure, Meaning & Evidence** | Triển khai trọn vẹn `6` chặng kể + `Selected Sources / End Screen` (`B01..B22`), giải sớm `Ontos` tại `B01`, mở nhánh QĐNDVN thực chất từ `B06` (`1959`) & `B09` (`1969–70`), giữ đầy đủ `Mandatory Counter-Evidence` (`MACOV`, `M114`, `LVTP-5`, `Sheridan 15/2`, `Bến Hải 4/1972`, `Bến Hét`). | 1,104 *(nháp)* | — | 2026-12-15 | Kiểm chéo từng mệnh đề với `02 v1.1`; xóa chi tiết sửa chữa/vượt sông kỹ thuật `[BAN-06]`. |
| **Pass B: Narrative Craft & Niche Voice** | Dệt mạch suy nghĩ liên tục qua *bridging questions*, *understatement* & *callbacks* (`B01 -> B11`, `B03/B10 -> B19`); tách hẳn vùng hài hành chính/ngôn từ khỏi `[STRICT NO-HUMOR ZONE]` (`B07`, Huế `B11`, `B12`, nổ `B13`, `B15–B17`, `B20`). | 1,015 *(mở gạch nối)* | — | 2026-12-15 | Thực hành *Cold Read* toàn bài (không tag) và *Expressive Read* `8` chiều (`§2c`). |
| **Pass C: Editorial Refinement & Listening Experience** | Gọt gọn mọi beat lọt dưới trần nháp `04 v1.1` (`<= 1,019` đơn vị đọc, từng beat `<= draft`), kiểm `check_narration.py --lang en`, khóa chính tả đọc âm TTS, kiểm `AA-22` 1:1 với `05b` (`T01..T70`), và gen/đo đủ `70/70` take thật `Chuck Miller · eleven_v4`. | **931** *(đơn vị đọc mở gạch nối · `846` token cách trắng)* | `145.4 WPM` *(thực đo `931 / 384.08 s`)* | 2026-12-15 | `0` beat vượt trần nháp `04 v1.1`; tổng `70/70` file TTS thật đạt **`384.08 s` (`6:24.08`)** (`7.08 MiB`, `0` lỗi giải mã, `max_zcr <= 0.4559`). |

- **Tổng đơn vị lời bản cuối:** **`931` đơn vị đọc mở gạch nối** (`846` token cách trắng) trên **`70` câu (`T01..T70`)** (`B21` `VO=N/A` không lời).
- **Thời lượng (`AA-23` · ĐÃ ĐO TAKE THẬT):** `70/70` file `Chuck Miller · eleven_v4` (`voice_id: HIGUfNOdjuWQwwapnTRW`) đạt **`384.08 s` (`6:24.08`) VO thực đo** (`7.08 MiB`, `44100 Hz mono`, `errors=0`, ~`145.4 WPM` thực tế rất gần ngưỡng `148 WPM` ước tính). Cộng khoảng nghỉ tự nhiên giữa các câu (`D-212`) + các nhịp hình/lặng có chủ đích + `11.0 s` `Selected Sources` (`B21`) + `15.0 s` `End Screen` (`B22`) cho tổng dựng dự kiến **`~460–495 s` (`7:40–8:15`, cùng nhịp tự nhiên `EP-01` `8:46` — `0` *retime* ép giọng và `0` độn ảnh tĩnh theo `D-163`)**.
- **Tốc độ tham chiếu:** Tiếng Anh `Long 16:9` · `148 words/min` (`basis=effective`).
- **Vector độ dài câu từ `check_narration.py`:** `check_narration.py --lang en` (`96` đoạn tách câu, `0` câu `> 25` từ): `Sentence lengths: 1 11 13 8 0 8 15 11 0 13 17 2 4 0 14 10 22 0 8 13 11 0 9 12 13 0 10 9 13 16 0 5 17 13 0 17 15 16 0 6 14 7 9 5 0 7 12 7 15 0 9 6 4 8 21 0 6 16 7 16 14 0 9 10 22 12 0 9 9 15 9 0 15 8 19 0 9 11 11 0 11 15 15 0 15 11 15 4 4 0 9 15 7 6 0 12` · `8/11 PASS`, `3 REVIEW` (tín hiệu tham khảo, đều giữ nguyên theo ngữ cảnh: `NR-2` từ các nhịp ngắt có chủ đích *"Fair enough... though the mud disagreed."*, *"The parts were there. The inventory was not."*, *"Paperwork took a little longer."*; `NR-7` `3` câu hỏi trải đều 10 phút tại `B02`, `B12`, `B18`; `NR-11` `4` câu trung bình `9-9-15-9` giữ nhịp điềm tĩnh `[STRICT NO-HUMOR ZONE]` ở Bến Hét `B15`).
- **Phương án mở đầu đã chọn:** Mở lạnh bằng `VF-11` (`M50 Ontos` lăn xích `1962 Demo`), phản ứng tự nhiên rồi định danh và giải thích ngay nhiệm vụ chống tăng ban đầu trong `B01` (không treo bí ẩn tới giữa phim), nối liền sang dàn xe đa lực lượng (`M113`, `M48`, `PT-76/T-54`) ở `B02` để đáp lại trọn vẹn lời hứa `Title A`.

---

## 2. Kịch bản Chi tiết từng Cảnh (Scene-by-Scene Script)

<!-- REQUIRED: SCENE_SCRIPT_BLOCKS -->
<!-- RULE: Mọi câu khẳng định dữ kiện phải ghi kèm mã bằng chứng [F-n], nhận định [I-n], giả thuyết [H-n] hoặc giai thoại [U-n]. -->
<!-- RULE: CẤM TUYỆT ĐỐI BỊA ĐẶT TÂM LÝ [RED-03] (Không tự suy diễn nội tâm hoặc bịa thoại khi không có nhật ký/hồi ký gốc). -->

> **Ghi chú đồng bộ thời lượng thực đo (`QG-6 · VP-042_en`):** Các mốc giờ dưới tiêu đề Beat (`0:00 - 10:05`) là **mốc ước lượng nháp từ `04 v1.1`** trước khi thu giọng. Tổng độ dài thực đo của `70/70` tệp giọng `Chuck Miller` là **`384.08 s` (`6:24.08`)** và tổng thời lượng dựng chuẩn sau nhịp nghỉ hữu cơ (`D-212`) là **`468.50 s` (`7:48.50`)** (`S01..S35`) — ánh xạ từng giây chính xác nằm tại [`06_VISUAL_STORYBOARD.md`](06_VISUAL_STORYBOARD.md) §2 & §3. Toàn bộ lời đọc `T01..T70` giữ nguyên `100%` không đổi.

### Phân đoạn 1 (`SEQ-01`): The Oddest Machines (`0:00 - 0:42`)

#### Beat `B01` (`0:00 - 0:22` · `22s`: `non_vo=3s`, `VO avail=19s` · trần `38`, viết `35` từ) — Visual Surprise & Early Ontos Answer
- **Tín hiệu hình ảnh (Visual Cue):** `[HOOK-CONTRAST]` Mở `1.5 s` hình chuyển động trước trên `VF-11` (`720×480 DAR 4:3`, gắn nhãn `U.S. DoD 1962 Demo`), chuyển sang ảnh màu `VA-10` (`VN 1967`, `PD`) thấy rõ `6` nòng `106mm`. Không gọi `"tiny tank"` hay `"The Thing"`.
- **Tín hiệu âm thanh / Khoảng lặng (`non_vo`):** `1.5 s` hình dẫn trước lời + `1.5 s` phản ứng nhìn `Ontos` (`0` SFX súng/động cơ giả đồng bộ trên clip câm `-an`); *curious pulse* nhẹ.
- **Lời dẫn (Narration):**
  > Well... that's certainly one way to stand out in a parking lot. Meet the M-fifty Ontos — an armored tracked vehicle carrying six heavy recoilless rifles. `[F-09]` Marines originally fielded it to hunt enemy tanks. `[F-09]`

#### Beat `B02` (`0:22 - 0:42` · `20s`: `non_vo=1s`, `VO avail=19s` · trần `38`, viết `34` từ) — Multi-Force Scope & Terrain Puzzle
- **Tín hiệu hình ảnh (Visual Cue):** `[ORIENTATION]` Nối `VF-01` (`M113` lội lau sậy Đồng Tháp Mười `1967`) $\rightarrow$ `VA-23` (`M48` xịt bùn đỏ `1971`, crop viền) $\rightarrow$ `VA-19` & `VA-15` (`PT-76` & `T-54`, gắn rõ `Museum Reference`). Không ghép ảnh tạo cảm giác đang đối đầu chung một trận.
- **Tín hiệu âm thanh (Audio Cue):** Nhịp tò mò mở rộng phối khí gọn sang câu hỏi trung tâm.
- **Lời dẫn (Narration):**
  > Yet helicopters and infantry weren't the whole war. American, South Vietnamese, and North Vietnamese forces all sent very different armor into the mud. `[F-01, I-04]` So why did early planners doubt tanks belonged here at all? `[F-01]`

---

### Phân đoạn 2 (`SEQ-02`): Paper vs. Mud (`0:42 - 2:20`)

#### Beat `B03` (`0:42 - 1:06` · `24s`: `non_vo=2s`, `VO avail=22s` · trần `43`, viết `39` từ) — Pre-War Doubt vs `MACOV` (`1967`)
- **Tín hiệu hình ảnh (Visual Cue):** `[PROOF]` `VF-03` (`M48A3` cuộn bụi) + `VF-07` (`1966` đoàn xe lội bùn), phủ đồ họa số liệu trong suốt (`BP-03`) hiển thị đúng `61% dry / 46% wet (with organic support)`. Chuyển số liệu phụ về Research Notes.
- **Tín hiệu âm thanh (Audio Cue):** `1.0 s` nhịp *deadpan* trước câu cuối; không âm nổ hay tiếng cười thu sẵn.
- **Lời dẫn (Narration):**
  > Before sixty-five, American armor schools barely taught Vietnam, leaving early tanks parked behind. `[F-01]` Then a nineteen sixty-seven survey rated terrain sixty-one percent workable dry, and forty-six wet — with organic support. `[F-02]` Fair enough... though the mud disagreed. `[F-02]`

#### Beat `B04` (`1:06 - 1:34` · `28s`: `non_vo=1s`, `VO avail=27s` · trần `54`, viết `48` từ) — `M48A3` Across Forces & Vocabulary Gap
- **Tín hiệu hình ảnh (Visual Cue):** `[SCALE]` `VF-05` (`M48` húc rừng) $\rightarrow$ `VA-01` (An Lão `1967`, crop viền) $\rightarrow$ `VA-23` (rửa bùn `1971`). Khi nhắc `ARVN 20th Armor` (`1971`), giữ khung trang trọng, tuyệt đối không giễu cợt chuyện ngôn từ.
- **Tín hiệu âm thanh (Audio Cue):** Giữ giọng đều ấm, tôn trọng người lính chuyển loại khẩn cấp.
- **Lời dẫn (Narration):**
  > Marine M-forty-eight tanks landed at Da Nang in nineteen sixty-five, followed by Army units. `[F-08]` In nineteen seventy-one, South Vietnam's Twentieth Armor converted to them. `[F-08]` American records noted a genuine hurdle: Vietnamese had no ready term for its ballistic computer, briefly translating it as an adding machine. `[F-08, U-01]`

#### Beat `B05` (`1:34 - 1:56` · `22s`: `non_vo=1s`, `VO avail=21s` · trần `42`, viết `41` từ) — `M41A3` in `ARVN` & `M41-A1` in `J16`
- **Tín hiệu hình ảnh (Visual Cue):** `[CONTRAST]` `VA-06` (`M41` huấn luyện VNCH) $\rightarrow$ `VA-07` (`M41` Sài Gòn `5/1968`) $\rightarrow$ `VA-08` (`M41` số hiệu `46646` tại Đông Hà, crop sạch biển hiệu hiện đại), giữ tách rõ mã biến thể theo từng nguồn (`F-07`).
- **Tín hiệu âm thanh (Audio Cue):** Đổi sắc nhẹ tạo cảm giác bất ngờ khi chiếc xe đi sang ngữ cảnh phía Bắc.
- **Lời dẫn (Narration):**
  > Beside the heavy Pattons stood the lighter M-forty-one. `[F-07]` South Vietnam fielded five squadrons by late nineteen sixty-five, from Saigon to Laos. `[F-07]` Yet North Vietnamese units also captured an M-forty-one-A-one to train crews. `[F-07]`

#### Beat `B06` (`1:56 - 2:20` · `24s`: `non_vo=2s`, `VO avail=22s` · trần `42`, viết `36` từ) — PAVN Regiment `202` (`1959`)
- **Tín hiệu hình ảnh (Visual Cue):** `[ORIENTATION]` Thẻ niên biểu `T4` tách riêng mốc `1955` học viên $\rightarrow$ `Oct 1959` Trung đoàn `202` $\rightarrow$ `1965` `E203` kèm ảnh bảo tàng `VA-15` & `VA-19` (`Museum Reference`, không ghép cùng trận với `VA-01`).
- **Tín hiệu âm thanh (Audio Cue):** Nhạc thoáng nhẹ hơn, khơi tò mò sang chặng con người.
- **Lời dẫn (Narration):**
  > North Vietnam didn't wait for American tanks to land. `[F-13]` In October nineteen fifty-nine, it founded its first tank regiment, the Two-oh-Two. `[F-13]` That was nearly six years before Marines landed their Pattons at Da Nang. `[F-13, F-08]`

---

### Phân đoạn 3 (`SEQ-03`): People Before Machines (`2:20 - 4:18`)

#### Beat `B07` (`2:20 - 2:50` · `30s`: `non_vo=2s`, `VO avail=28s` · trần `56`, viết `54` từ) — `[STRICT NO-HUMOR ZONE]` `M113` & Ap Bac Shield Origin
- **Tín hiệu hình ảnh (Visual Cue):** `[PROOF]` `VF-04` (`ACAV` rừng cao su) $\rightarrow$ `VA-03` (`M113 ACAV` thấy rõ khiên thép, crop biên phải) $\rightarrow$ `VA-04` (`M113` mở đường). `0` sơ đồ hàn cắt `[BAN-06]`, `0` ảnh thương tích `[BAN-01]`.
- **Tín hiệu âm thanh / Khoảng lặng (`non_vo`):** **`2.0 s` nhịp chuyển trung tính hoàn toàn** trước lời để ngắt dứt khoát khỏi hài; rút nhạc nền nhẹ xuống.
- **Lời dẫn (Narration):**
  > Still, heavy tanks couldn't carry infantry across flooded rice fields. `[F-02, F-03]` That job fell to an aluminum carrier: the M-one-thirteen. `[F-03]` At Ap Bac in early nineteen sixty-three, at least fourteen gunners were killed. `[F-03]` So South Vietnamese regiments added forty-six armor shields — creating the design American units later called A-C-A-V. `[F-03, F-04]`

#### Beat `B08` (`2:50 - 3:20` · `30s`: `non_vo=1s`, `VO avail=29s` · trần `54`, viết `39` từ) — `ARVN` Field Maintenance (`1963–1965`)
- **Tín hiệu hình ảnh (Visual Cue):** `[PROOF]` `VF-02` (`1967` Đồng Tháp Mười — **ghi nhãn rõ bối cảnh địa hình `1967`, không minh họa trực tiếp sự kiện VNCH `1963–65`**) $\rightarrow$ `VF-06` (`M113` đồng cỏ). Không mô tả mẹo sửa chữa kỹ thuật chi tiết `[BAN-06]`.
- **Tín hiệu âm thanh (Audio Cue):** Âm sắc ấm áp thán phục sự tháo vát; giữ tốc độ ổn định.
- **Lời dẫn (Narration):**
  > Shields weren't the only improvisation. `[F-05]` Official American histories describe South Vietnamese mechanics between nineteen sixty-three and sixty-five maintaining over ninety percent readiness. `[F-05, U-01]` Without standard recovery trucks or spare shipments, field ingenuity kept broken metal moving. `[F-05, I-03]`

#### Beat `B09` (`3:20 - 3:52` · `32s`: `non_vo=2s`, `VO avail=30s` · trần `55`, viết `50` từ) — PAVN Logistics Endurance (`1969–1970`, `10/11 PT-76`)
- **Tín hiệu hình ảnh (Visual Cue):** `[CINEMATIC EXHIBITION]` Chi tiết xích & bánh chịu lực trên `VA-19` (`T6 Museum Reference · 1969–70 Context`) + thẻ trích quy gán *Gen. Le Xuan Kien / Armor Corps History* (tách rõ thời kỳ với `B08`).
- **Tín hiệu âm thanh (Audio Cue):** Nhịp nối nhân bản đồng điệu nhưng khác giai đoạn; `1 s` nhìn cuối chi tiết xích.
- **Lời dẫn (Narration):**
  > Years later, on a very different front in Laos, North Vietnamese crews faced their own mechanical wall. `[F-16, I-03]` During the nineteen sixty-nine march, severe track and wheel failures crippled nearly the entire unit. `[F-16]` Yet Vietnamese armor accounts record crews and support trucks still getting ten of eleven tanks there. `[F-16, I-03, U-01]`

#### Beat `B10` (`3:52 - 4:18` · `26s`: `non_vo=2s`, `VO avail=24s` · trần `48`, viết `45` từ) — `SUPPORT` Cameo: `M114` Paperwork Lag
- **Tín hiệu hình ảnh (Visual Cue):** `[CONTRAST]` Canvas gọn `BP-05` đối chiếu `VA-09` (`3000×2310` `M114` thân thấp) cạnh `VF-01` (`M113` trèo bờ lầy). Không hộp bảng thông số kỹ thuật.
- **Tín hiệu âm thanh (Audio Cue):** Quay lại nét nhẹ nhàng hóm hỉnh; dành `1 s` khoảng ngưng nhẹ trước câu chốt *Paperwork took a little longer.*
- **Lời dẫn (Narration):**
  > Not every carrier kept rolling, though. While the M-one-thirteen thrived, the newer M-one-fourteen scout vehicle bogged down climbing muddy banks. `[F-06]` South Vietnam replaced theirs in nineteen sixty-four. `[F-06]` The American Army finally dropped it in nineteen seventy-three. Paperwork took a little longer. `[F-06]`

---

### Phân đoạn 4 (`SEQ-04`): The Odd Ones Revisited (`4:18 - 6:02`)

#### Beat `B11` (`4:18 - 4:48` · `30s`: `non_vo=2s`, `VO avail=28s` · trần `53`, viết `43` từ) — `Ontos` Callback & `[NO-HUMOR ZONE]` Hue `1968`
- **Tín hiệu hình ảnh (Visual Cue):** `[HOOK-CONTRAST]` -> `[PROOF]` `VA-12` (`T6` cận `6` nòng không lặp lại joke `B01`) $\rightarrow$ nhịp chuyển trung tính sang `VA-11` (`Hue 2/1968`, `USMC Archives CC BY 2.0`, crop viền trắng, sắc lạnh nghiêm túc). `0` `"The Thing"` `U-02`, `0` hiệu năng xuyên phá `[BAN-06]`.
- **Tín hiệu âm thanh (Audio Cue):** Từ nhẹ nhàng hạ xuống điềm tĩnh ngay trước câu *Hue in February nineteen sixty-eight.*
- **Lời dẫn (Narration):**
  > That returns us to our six-barreled curiosity. `[F-09]` Built for anti-tank battalions, Marines shrank Ontos units by late nineteen sixty-seven. `[F-09]` Then came Hue in February nineteen sixty-eight. `[F-09]` During intense street battles, Marine leaders counted on it to clear paths through masonry walls. `[F-09, I-04]`

#### Beat `B12` (`4:48 - 5:22` · `34s`: `non_vo=2s`, `VO avail=32s` · trần `55`, viết `50` từ) — `SUPPORT`: `LVTP-5` & Rooftop Riding (`Weise`)
- **Tín hiệu hình ảnh (Visual Cue):** `[OBSERVATION]` -> `[PROOF]` `VF-10` (`1962 Demo` ghi nhãn rõ) $\rightarrow$ `VA-13` (`1968` đổ bộ) $\rightarrow$ dừng mắt trên `VA-14` (`6/1969` `USMC Archives CC BY 2.0`, lính ngồi kín nóc xe) trước khi giải thích theo hồi ức `Weise`. `[NO-HUMOR ZONE]`.
- **Tín hiệu âm thanh (Audio Cue):** Nhịp đặt câu hỏi tò mò nhưng nghiêm túc; `0` tiếng cười.
- **Lời dẫn (Narration):**
  > Or look at this forty-five short-ton Marine landing tractor. `[F-10]` Notice where those Marines are sitting? Right on the roof. `[F-10]` A photograph alone can't prove each rider's motive. `[F-10]` Yet Marine Brigadier General William Weise recalled troops avoided riding inside because fuel tanks ran beneath the floor in mine-heavy terrain. `[F-10]`

#### Beat `B13` (`5:22 - 6:02` · `40s`: `non_vo=3s`, `VO avail=37s` · trần `66`, viết `64` từ) — `Sheridan`: Procurement Irony vs `[STRICT NO-HUMOR ZONE]` `15/2/1969`
- **Tín hiệu hình ảnh (Visual Cue):** `[METAPHOR]` -> `[PROOF]` Dùng `VF-08` / `VF-09` (**ghi nhãn lớn rõ `1960s U.S. Training`, chỉ dùng cho đoạn mua sắm `$300,000`**), sau đó **cắt sang nền tối & ảnh thực địa tĩnh `VA-16` (`5K`) / `VA-17`** cho sự cố `15/2/1969` (`0` dùng phim tập trận minh họa tai nạn).
- **Tín hiệu âm thanh / Khoảng lặng (`non_vo`):** Sau câu `$300k`, đặt **`2.0 s` khoảng chuyển trung tính + tắt hẳn nhịp nhạc hài** trước `T43–T45` (`[STRICT NO-HUMOR ZONE]`).
- **Lời dẫn (Narration):**
  > Then there was the M-five-fifty-one Sheridan. `[F-11]` When commanders earlier saw it lacking main ammunition, one called it a three-hundred-thousand-dollar machine gun platform. `[F-11]` That procurement joke ended fast in combat. On February fifteenth, nineteen sixty-nine, its first action triggered a devastating blast from combustible shell casings. `[F-12]` Other crews later praised its canister firepower, yet that first shock shook unit confidence. `[F-12]`

---

### Phân đoạn 5 (`SEQ-05`): A Wider War (`6:02 - 8:39`)

#### Beat `B14` (`6:02 - 6:40` · `38s`: `non_vo=2s`, `VO avail=36s` · trần `65`, viết `64` từ) — Lang Vei (`1968`): Van Kieu Villagers & `CIA L-4878`
- **Tín hiệu hình ảnh (Visual Cue):** `[ORIENTATION]` -> `[PROOF]` Bản đồ `T4` (`CH-12`, định vị `Khe Sanh / Lang Vei / Se Pon` so với `Hue`, đủ Hoàng Sa/Trường Sa nếu bao phủ `D-147`) + `Archival Discovery` hồ sơ `CIA NPIC L-4878` (`SRC-622`, `26/2/1968`) + `VA-19` (`Museum Reference`). `0` kỹ thuật vượt sông `[BAN-06]`.
- **Tín hiệu âm thanh (Audio Cue):** Nhạc thoáng, tinh tế và trang trọng hơn khi mở góc nhìn phía Việt Nam (`1 s` dừng đọc hồ sơ `CIA`).
- **Lời dẫn (Narration):**
  > Meanwhile, heavy steel had already crossed from North Vietnam. `[F-14]` In nineteen sixty-seven, Battalion One-Ninety-Eight drove twenty-two P-T-seventy-six tanks south. `[F-14]` Before Lang Vei in February nineteen sixty-eight, local Van Kieu villagers built bamboo rafts and carried shells across the Se Pon River. `[F-14]` Weeks later, declassified C-I-A photo analysts spotted those tracks and three tanks. `[F-14]`

#### Beat `B15` (`6:40 - 7:10` · `30s`: `non_vo=2s`, `VO avail=28s` · trần `48`, viết `45` từ) — `[STRICT NO-HUMOR ZONE]` Ben Het (`3/3/1969`)
- **Tín hiệu hình ảnh (Visual Cue):** `[PROOF]` Ảnh thực địa `VA-18` (`PT-76` bị phá hủy tại Bến Hét `3/1969` — `0` thi thể `[BAN-01]`, chú thích sửa lỗi năm `1968` của file gốc) + `T4` điểm vị Tây Nguyên.
- **Tín hiệu âm thanh (Audio Cue):** Trầm tĩnh khách quan, tôn trọng thương vong hai phía (`0` SFX nổ/bắn).
- **Lời dẫn (Narration):**
  > A year later came Ben Het, March nineteen sixty-nine. `[F-15]` People often call it the war's only tank-on-tank battle. `[I-01]` Both American and Vietnamese records confirm losses on both sides, including two American tankers killed. `[F-15, I-01]` It was only the sole clash involving American tanks. `[F-15, I-01]`

#### Beat `B16` (`7:10 - 7:40` · `30s`: `non_vo=1s`, `VO avail=29s` · trần `54`, viết `47` từ) — `SUPPORT`: `K-63`, `BTR-50PK` & Ben Hai River Counter-Evidence
- **Tín hiệu hình ảnh (Visual Cue):** `[PROOF]` `VA-22` (`Type 63 / K-63`, crop bỏ biển chữ góc phải, nhãn `Beijing Museum Reference`) $\rightarrow$ `VA-20` (`BTR-50PK`, `Bukvoed CC BY 2.5`, `Latrun Museum Reference`) + `T4` thẻ `1971 -> 4/1972`. `[NO-HUMOR ZONE]` ở tổn thất Bến Hải.
- **Tín hiệu âm thanh (Audio Cue):** Nhịp đều, giữ công tâm bằng chứng trái chiều.
- **Lời dẫn (Narration):**
  > After nineteen seventy-one, North Vietnam mechanized Regiment Two-oh-Two with Soviet B-T-R-fifty and Chinese K-sixty-three carriers. `[F-18]` Like American designs, amphibious steel had real limits. `[F-19, I-02]` Crossing the Ben Hai River in April nineteen seventy-two, many vehicles ran aground and suffered bombing in the open. `[F-19, I-02]`

#### Beat `B17` (`7:40 - 8:09` · `29s`: `non_vo=2s`, `VO avail=27s` · trần `49`, viết `40` từ) — `[NO-HUMOR ZONE]` Quang Tri (`1972`): `T-54 / T-55` vs `ARVN M48A3`
- **Tín hiệu hình ảnh (Visual Cue):** `[SCALE]` `VA-15` (`T-54` Bảo tàng Hà Nội `CC BY-SA 4.0`) + bản đồ khu vực `Quang Tri 1972` (`T4`, `CH-12`) + `VA-01` (khung bối cảnh `M48` tách bạch). Không biến thành bảng thiệt hại chiến thuật `[BAN-06]`.
- **Tín hiệu âm thanh (Audio Cue):** Giữ giọng điềm tĩnh tôn trọng tổn thất hai phía (`F-17`).
- **Lời dẫn (Narration):**
  > Across Quang Tri that same spring, medium tanks collided. `[F-17]` North Vietnam's thirty-six-ton T-fifty-four and T-fifty-five tanks met South Vietnamese M-forty-eight-A-threes. `[F-17, I-01]` Both sides' records confirm steep losses — far from an infantry-only war. `[F-17, U-01]`

#### Beat `B18` (`8:09 - 8:39` · `30s`: `non_vo=2s`, `VO avail=28s` · trần `50`, viết `44` từ) — `1975` & Surviving Museum Relics
- **Tín hiệu hình ảnh (Visual Cue):** `[CINEMATIC EXHIBITION]` `VA-21` (`T-54` số `848` tại TP.HCM — ghi rõ số hiệu trưng bày hiện đại, không giả làm `843` hay `390`) + `VA-15` + thẻ niên đại `30 April 1975` trang nhã (`0` nhạc chiến thắng).
- **Tín hiệu âm thanh (Audio Cue):** Chuyển nhẹ sang âm sắc chiêm nghiệm trước câu hỏi kết nối sang `B19`.
- **Lời dẫn (Narration):**
  > By nineteen seventy-five, North Vietnam concentrated over five hundred armored vehicles. `[F-20]` On April thirtieth, tank Three-Ninety, tank Eight-Forty-Three, and carrier R-Fifteen reached Independence Palace in Saigon. `[F-20]` Today they stand in museums, leaving one question: what actually kept hundreds of machines running? `[F-20, I-03]`

---

### Phân đoạn 6 (`SEQ-06`): Keeping Them Running (`8:39 - 9:39`)

#### Beat `B19` (`8:39 - 9:11` · `32s`: `non_vo=2s`, `VO avail=30s` · trần `55`, viết `50` từ) — Supply Chain, Scrounging & Okinawa `26 Acres` Callback
- **Tín hiệu hình ảnh (Visual Cue):** `[METAPHOR]` -> `[PROOF]` `VA-05` (`M88` cẩu `M113` `1971`) + `VF-02` (`M113` kéo dây cáp trong bùn `1967`) + đồ họa typography sạch `T4`: `26 ACRES — NO INVENTORY CATALOG` (tôn trọng nguyên văn không nói mất tích).
- **Tín hiệu âm thanh (Audio Cue):** *Reprise* nhẹ motif mở đầu, ngưng nửa nhịp trước *"The inventory was not."*
- **Lời dẫn (Narration):**
  > Even America's vast supply chain only met fifty to sixty percent of armor spare demands. `[F-21]` Mechanics filled the rest by stripping wrecks and scrounging Saigon depots. `[F-21]` And after the war, auditors opened twenty-six acres of containers in Okinawa lacking inventory lists. `[F-21]` The parts were there. The inventory was not. `[F-21]`

#### Beat `B20` (`9:11 - 9:39` · `28s`: `non_vo=3s`, `VO avail=25s` · trần `42`, viết `40` từ) — Human Closure
- **Tín hiệu hình ảnh (Visual Cue):** `[BREATH]` `VA-23` (lính dùng vòi áp lực xịt rửa lớp bùn đỏ trên xích `M48A3`) $\rightarrow$ `Human Reflection` tĩnh lắng `3.0 s` cuối trên hiện vật bảo tàng (`VA-15` / `VA-21`, `0` meme/chữ đùa).
- **Tín hiệu âm thanh / Khoảng lặng (`non_vo`):** Nhạc dây ấm lắng, dành `3.0 s` giữ khung cuối trước khi sang bảng nguồn `B21`.
- **Lời dẫn (Narration):**
  > In the end, steel never crossed Vietnam by itself. `[I-03]` From mud-caked American Pattons to mechanics on both Vietnamese sides, human grit kept metal moving. `[F-05, F-16, I-03]` A tank looks impressive in a museum. Keeping it alive is another story. `[I-03]`

---

### Phân đoạn 7 (`SEQ-07`): Selected Sources & End Screen (`9:39 - 10:05`)

#### Beat `B21` (`9:39 - 9:50` · `11s`: `non_vo=11s`, `VO=N/A`) — `Selected Sources` Card
- **Tín hiệu hình ảnh (Visual Cue):** `[PROOF]` Màn **`Selected Sources`** tách biệt hoàn toàn (`BP-04`, chữ lớn thoáng dễ đọc trên điện thoại): *U.S. Army CMH Mounted Combat*, *USMC Histories 1965 & 1968*, *CIA/NPIC L-4878*, *Bảo tàng LSQS VN / Nhân Dân / Thanh Niên*, ghi công `CC BY / CC BY-SA` và đường dẫn Research Notes công khai.
- **Tín hiệu âm thanh (Audio Cue):** Nhạc kết êm không lời suốt `11 s`.
- **Lời dẫn (Narration):** Không có lời.

#### Beat `B22` (`9:50 - 10:05` · `15s`: `non_vo=6s`, `VO avail=9s` · trần `12`, viết `12` từ) — Native `End Screen` & `EP-01` CTA
- **Tín hiệu hình ảnh (Visual Cue):** `[ORIENTATION]` Màn hình **`End Screen` native `15 s`** (`#0F1216`, *WHERE THEY STOOD* bên trái, nửa phải để sạch cho thẻ video **`EP-01` (*The Weapons of the Vietnam War Explained*)** và nút Subscribe).
- **Tín hiệu âm thanh (Audio Cue):** Giữ `2 s` đầu chuyển sang End Screen, đọc nhẹ câu mời duy nhất rồi để `4 s` đuôi nhạc kết fade out tự nhiên (`D-215`, `CH-9`).
- **Lời dẫn (Narration):**
  > Next, see what infantry carried beside this armor in our Weapons episode.

---

**Bàn giao phần kết và nguồn (`QG-5 -> QG-6`):**
- Tách bạch `11 s` `Selected Sources` (`B21`) trước `15 s` `End Screen` (`B22`), trỏ trực tiếp tới **`EP-01`** (*The Weapons of the Vietnam War Explained*, đã công khai).
- Toàn bộ ghi công `7` ảnh `CC BY / CC BY-SA` (`VA-11, 12, 14, 15, 19, 20, 21`) và phạm vi bất định (`U-01` góc nhìn VNCH qua CMH, `U-02` không dùng `"The Thing"`, tỷ lệ `MACOV` / `>90%` / `10/11` / `Okinawa`) chuyển đầy đủ vào `Episode-Research-Notes.md`.

## 2b. Kiểm toán Giả định Khán giả & Độ chuẩn Chứng cứ (`AA-01`..`AA-24`)

| Mã `AA-nn` | Vị trí (`Beat / Câu`) | Phát hiện giả định (Kịch bản đang mặc định gì?) | Mức độ (`High` / `Medium` / `Low`) | Đề xuất & Trạng thái xử lý |
| :---: | :---: | :--- | :---: | :--- |
| `AA-02` | `B01, B04, B07, B12, B16` | Tên mã `Ontos`, `M48`, `ACAV`, `LVTP-5`, `K-63` xa lạ với khán giả phổ thông (`NO PRIOR MODEL`). | `Medium` | Luôn gọi chức năng trước tên (*"armored tracked vehicle carrying six heavy recoilless rifles"*, *"aluminum carrier"*, *"forty-five short-ton Marine landing tractor"*). |
| `AA-07` | `B01, B06, B08, B13, B18` | Các clip huấn luyện (`VF-08..11`), ảnh bảo tàng (`VA-15, 19..22`) và `VF-02` (`1967` tại `B08`) dễ bị hiểu nhầm là phim trận đánh cùng năm. | `High` | Khóa bắt buộc nhãn niên đại & ngữ cảnh rõ trên khung hình (`1962 Demo`, `1960s U.S. Training`, `Museum Reference`, `1967 Terrain Context`; `VA-21` ghi rõ `#848`). |
| `AA-08/18` | `B03, B08, B17, B19` | Tỷ lệ `61%/46%`, `>90%`, khối lượng `tons`/`tấn` và container `Okinawa` dễ bị hiểu thành thống kê toàn cuộc chiến hoặc mất tích hẳn. | `High` | Giữ đúng điều kiện *with organic support* (`B03`), giới hạn *1963–65* (`B08`), đơn vị `short-ton` (`B12`) vs `thirty-six-ton` (`B17`), và `"lacking inventory lists"` (`B19`). |
| `AA-19` | `B11, B12, B15` | Ranh giới không suy diễn động cơ từ ảnh `VA-14` (`B12`), không nói `"The Thing"` (`U-02`) và không biến Bến Hét thành trận duy nhất của cả cuộc chiến (`I-01`). | `High` | Đã ghi rõ *"A photograph alone can't prove each rider's motive"* (`B12`), quy gán `Weise`, tách *only the sole clash involving American tanks* (`B15`), `0` dùng `"The Thing"`. |
| `AA-22` / `AA-23` | `B01..B22` | Đối khớp 1:1 giữa `05`, `05b §3b` (`0` tag), `05b §4` (`Eleven v4` allowlist) và trần nháp `1,019` từ của `04 v1.1`. | `High` | **Đạt parity:** `931` từ đọc mở gạch nối (`846` token cách trắng) trên `70` câu (`T01..T70`, `05 == 05b §3b == 05b §4` `True`); mọi beat `B01..B22` đều `<= draft ceiling` của `04 v1.1`. |
| `AA-24` | `B21..B22` | Tách thẻ nguồn khỏi End Screen và không nhồi 2 CTA. | `Medium` | Đã tách `11 s` `Selected Sources` $\rightarrow$ `15 s` `End Screen`, chỉ đọc `1` CTA duy nhất (`12` từ) sang `EP-01`. |

## 2c. Đọc Liên tục & Đánh giá Nghệ thuật Lời dẫn (`Cold Read`, `Expressive Read` & `8` Chiều Nghệ thuật · [`D-218`](../../../../../../Decisions/D-218_upgrade-layer-5-narrative-connectivity-expressive-scriptwriting-and-qg5.md))

- **Cold Read (đọc liên tục `05b §3b` `T01..T70`, bỏ qua Audio Tags & mã beat):** Mạch suy nghĩ trôi tự nhiên từ cú vào hình `Ontos` (`T01–T03`) $\rightarrow$ bối cảnh đa lực lượng (`T04–T06`) $\rightarrow$ `MACOV` (`T07–T09`) $\rightarrow$ `M48/M41/E202` (`T10–T18`) $\rightarrow$ nhịp chuyển nghiêm túc Ấp Bắc (`T19–T22`) $\rightarrow$ sáng kiến VNCH/QĐNDVN & `M114` *deadpan* (`T23–T32`) $\rightarrow$ `Ontos` Huế / `LVTP-5` / `Sheridan` (`T33–T45`) $\rightarrow$ `PT-76` / Bến Hét / `K-63` / Quảng Trị / `1975` (`T46–T62`) $\rightarrow$ *callback* Okinawa `26 acres` & kết nhân văn (`T63–T70`).
- **Expressive Read (đánh giá trước khi gắn Audio Tags):** Câu chữ tạo điểm rơi tự nhiên nhờ nhịp ngắn xen dài (*"Fair enough... though the mud disagreed."*, *"Paperwork took a little longer."*, *"The parts were there. The inventory was not."*), tự hạ nhiệt trước mọi vùng mất mát mà không cần mệnh lệnh diễn xuất cứng.

| Chiều đánh giá | Ghi nhận thực tế & Câu dẫn chứng | Câu / đoạn yếu đã phát hiện & Đề xuất sửa cụ thể | Trạng thái |
| :--- | :--- | :--- | :---: |
| 1. Narrative Connectivity | Chuỗi nối câu hỏi–khám phá giữ người xem đi liền qua `6` chặng (`B06` nối trước từ `B05`; `B18` mở thẳng sang `B19`). | Bỏ câu mở *"Now let's look at..."* hay *"The next vehicle is..."*; nối bằng ngữ nghĩa trực tiếp. | [x] |
| 2. Natural Spoken Language | Giữ tự nhiên bằng *weren't, didn't, couldn't, can't*, câu hỏi gọn 5–11 từ và số đọc nguyên âm tiết tiếng Anh. | Thay toàn bộ `"U.S."` thành `"American"` và đọc tách `M-five-fifty-one`, `B-T-R-fifty` để tránh vấp giọng TTS. | [x] |
| 3. Narrator Personality | Giữ đúng *Natural Amused Storyteller*: tò mò ở `T01`, khách quan tôn trọng ở `adding machine` (`T12`), đồng cảm ở `B07/B12/B15`. | Cắt chi tiết kỹ thuật phụ (`%` xích hỏng ở `B09`, banana stalks ở `B08`) để không biến người kể thành đọc hồ sơ sửa xe `[BAN-06]`. | [x] |
| 4. Emotional Range | Trải đủ cung bậc từ *lightly amused* (`B01`) $\rightarrow$ *dryly* (`B03/B10/B19`) $\rightarrow$ *sober/solemnly* (`B07, B11, B13, B15, B17`) $\rightarrow$ *warmly* (`B20`). | Tách hẳn bằng `2 s` chuyển tông trung tính trước `B07` (Ấp Bắc) và `B13` (nổ `15/2/1969`). | [x] |
| 5. Entertainment Value | Giải `Ontos` sớm ngay `B01` và giữ sự bất ngờ liên hoàn (`M41` trong hai phía, `26 acres` Okinawa). | Rút gọn `B17–B18` để đoạn `SEQ-05` không nặng thành tường thuật trận đánh. | [x] |
| 6. Humor & Wit Opportunities | Hài dựa `100%` trên hình dáng (`T01`), giấy tờ `MACOV` (`T09`), độ trễ hành chính `M114` (`T32`), `$300k` mua sắm (`T42`), Okinawa (`T66`). | Giữ `0` hài hước ở `B07`, Huế `B11`, `B12`, tai nạn `B13`, `B15–B17`, và câu kết `B20`. | [x] |
| 7. Setup, Payoff & Callback | *Setup* `Ontos` (`B01`) $\rightarrow$ *payoff* (`B11`); *setup* giấy tờ `MACOV` (`B03`) & `M114` (`B10`) $\rightarrow$ *callback* `Okinawa` (`B19`). | Bảo đảm `B11` không lặp lại nguyên văn câu đùa `B01`. | [x] |
| 8. Performability | `70` câu ngắn–trung bình sắc gọn, sẵn sàng gen từng câu `D-212`; giữ `B22` đúng `12` từ cho `1` CTA duy nhất. | Rà `§3b` sạch tag, chỉ giữ whitelist verified `Eleven v4` ở `§4` (`strip_voice_tags.py` exit `0`). | [x] |

## 3. Rà soát Tiêu chuẩn Cổng QG-5 (Evaluation Matrix)

- [x] `[QG5-CRIT-1]` (`[RULE-05-PASS-LOG]`): Pass Log ghi đủ `Pass A` (`1,104`), `Pass B` (`1,015`), `Pass C` (`931` từ đọc / `846` token cách trắng) ngày `2026-12-15`.
- [x] `[QG5-CRIT-2]` (`AA-23`): `931/1,019` từ trần nháp (`70/70` file take thật `Chuck Miller · eleven_v4` đo được **`384.08 s` / `6:24.08`**, tổng dựng tự nhiên dự kiến **`~7:40–8:20`**; xem chi tiết `05b §5`).
- [x] `[QG5-CRIT-3]` (`[RULE-05-TAGGING]`, `[RULE-05-LEVEL-FREEZING]`): `100%` gắn `[F-01..21]`, `[I-01..04]`, `[H-01]`, `[U-01]` và giữ nguyên bất định/phạm vi của `02 v1.1`.
- [x] `[QG5-CRIT-4]` (`[RULE-05-NO-FABRICATION]`, `[BAN-06]`): `0` bịa tâm lý `[RED-03]`, `0` hướng dẫn bảo trì/vượt sông/thuốc nổ/sát thương.
- [x] `[QG5-CRIT-5]` (`[RULE-05-PRONUNCIATION]`): Đủ bảng `/IPA/` trong `05b §2` cho toàn bộ mã xe & địa danh Việt Nam (`Ap Bac`, `Da Nang`, `Hue`, `Lang Vei`, `Se Pon`, `Ben Het`, `Ben Hai`, `Quang Tri`).
- [x] `[QG5-CRIT-6]`: Cửa mở `VF-11` giải sớm `Ontos` & mở đa lực lượng khớp `Title A` + `Concept 1`.
- [x] `[QG5-CRIT-7]` (`[RULE-05-AI-DELIVERY]`): Khớp `1:1` giữa `05`, `05b §3b` (`0` tag) và `§4` (`D-212`, chỉ dùng tag trong allowlist `03_STYLE_GUIDE.md` §4.1).
- [x] `[QG5-CRIT-8]`: Tách `11 s` `Selected Sources` (`B21`) $\rightarrow$ `15 s` `End Screen` (`B22`), trỏ `EP-01`.
- [x] `[QG5-CRIT-9]` (`[RULE-05-ORAL-SYNTAX]`): Đã sàng lọc `check_narration.py --lang en`.
- [x] `[QG5-CRIT-10]` (`[RULE-05-AUDIENCE-ASSUMPTION-AUDIT]`): Hoàn tất `§2b` `AA-01..24`.
- [x] `[QG5-CRIT-11]` (`Cold/Expressive Read` + `8` Chiều Nghệ thuật · `D-218`): Hoàn tất `§2c`, kiểm theo nguyên tắc `04 v1.1 §2b`.
