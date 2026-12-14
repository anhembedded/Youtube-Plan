# 05 — Kịch bản Hoàn chỉnh (Full Script — Bản ngắn 9:16)

<!-- SCHEMA: FULL_SCRIPT_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, LANG, LANG_ROLE, NICHE_NAME, DATE, STATUS -->
- **Video:** Why Early Vietnam Helicopters Bent Like Bananas *(phễu bản dài: `The Helicopters of the Vietnam War Explained`, slug `every-type-of-vietnam-war-helicopter-explained`)*
- **Định dạng:** Bản ngắn 9:16 <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Giọng kể & Nhịp (`ACTIVE_SCRIPT_PROFILE`):** `Profile A: Short 9:16` · *Historical Aviation Adventure Documentary* (`Curious, observant, lightly witty, crisp mobile hook`, [`03_STYLE_GUIDE.md` §4.1](../../../../rules/03_STYLE_GUIDE.md#41-bản-sắc-giọng-đọc-theo-trụ-cột--synthesis-rule) & [`../03_DIRECTOR_BLUEPRINT.md`](../03_DIRECTOR_BLUEPRINT.md) `v1.2`)
- **Ngôn ngữ:** Tiếng Anh (`Track EN` · `International-EN`) <!-- ENUM: "Tiếng Anh", "Tiếng Việt" -->
- **Vai trò ngôn ngữ:** Ngôn ngữ nguồn (`Source Language`, `Baseline EN`) <!-- ENUM: "Ngôn ngữ nguồn (Source Language)", "Ngôn ngữ chuyển thể theo D-127" -->
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes
- **Ngày lập:** 2026-12-14 <!-- FORMAT: YYYY-MM-DD -->
- **Quản lý phiên bản (`Versioning`):** `ARTIFACT_VERSION: 1.0` · `UPSTREAM_VERSIONS: 01 v1.1, 02 QG-2 PASS (v1.0), short/03 v1.2 (Option 3B: H-21, HG-1 LOCKED), short/04 v1.1 (🟢 PASS)` · `LAST_VALIDATED: 2026-12-14`
- **Cổng chất lượng:** `QG-5`
- **Trạng thái:** 🟢 Pass (QG-5) <!-- ENUM: "🟡 Draft", "🟢 Pass (QG-5)" -->

---

## 1. Nhật ký Ba Lượt Viết & Sàng lọc Nhịp câu (Pass Log & `check_narration.py` Vector)

<!-- REQUIRED: THREE_PASS_LOG_TABLE -->
| Lượt viết (Pass) | Mục tiêu trọng tâm | Số đơn vị lời | Đơn vị/phút nếu dùng | Ngày hoàn thành | Ghi chú thay đổi & Kiểm định |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Pass A: Structure, Meaning & Evidence** | Triển khai `4` pha của `short/04 v1.1` (`Option 3B: H-21`), giữ đúng mốc `12/1961` Sài Gòn & `6/1964` rút khỏi Lục quân Mỹ (`F-01`), tách rõ lý do piston nhiệt đới khỏi dáng cong thân máy. | `114` | — | `2026-12-14` | Đủ `F-01`, `F-02`, `F-03`, `I-01`; không đọc số lính/tốc độ hay tỷ lệ công suất. |
| **Pass B: Narrative Craft & Niche Voice** | Dựng giọng *Chuck Miller* gọn sắc trên feed dọc, giữ nét hóm nhẹ với biệt danh *"Flying Banana"*, payoff xong câu chuyện `H-21` trước khi gợi bản dài (`D-088`). | `109` | — | `2026-12-14` | Nối mượt sang `VF-03` Huey và teaser `VF-04`, `VA-12`, `VA-17` ở cuối `B04`. |
| **Pass C: Editorial Refinement & Listening Experience** | Gọt về đúng ngân sách `short/04 v1.1` (`100` từ thực đọc vs dự thảo `108` / trần `121`), kiểm parity `AA-22` sang `05b` (`T01..T07`), kiểm `check_narration.py` sạch `11/11 PASS`. | `100` | `165 words/min` (`effective`) | `2026-12-14` | `0` cảnh báo `check_narration.py`; `B05` giữ `VO=N/A` `5 s` sạch. |

- **Tổng đơn vị lời bản cuối:** `100` từ tiếng Anh thực đọc (`7` câu `T01..T07`; không tính thẻ nội bộ `[F-n]`).
- **Thời lượng tính (`AA-23`):** Tổng mạch `56.0 s` (`51.0 s` nội dung `B01..B04` + `5.0 s` tail sạch `B05`); `non_vo` tách riêng `7.0 s` (`1+2+2+2 s` ở `B01..B04`) + `5.0 s` `B05` = `12.0 s`; VO khả dụng `44.0 s`; thời lượng lời ước tính `100 × 60 ÷ 165 = 36.4 s` (`< 44.0 s`, mọi beat đều lọt gọn dưới trần `capacity`). Giọng thật chưa tạo/nghe (`pending audio & 1x listening check`).
- **Tốc độ tham chiếu:** Tiếng Anh (`en`, giọng *Chuck Miller*): `165 words/min` (`basis=effective`, dải chuẩn `160–180 WPM` cho Short `9:16` tại `03_STYLE_GUIDE.md` §4.2).
- **Vector độ dài câu từ `check_narration.py` (`Sentence lengths:`):** `14 16 10 17 12 14 17` (`11/11 PASS`, `0 REVIEW`).
- **Phương án mở đầu đã chọn:** Vào thẳng `VA-01` (`H-21C` `1963`) trong `0–3 s`, gọi ngay biệt danh *"Flying Banana"* và câu chuyện đến rồi biến mất sớm trước khi `Huey` phủ kín bầu trời — khớp chính xác `Packaging Title` (*Why Early Vietnam Helicopters Bent Like Bananas*) mà không hứa sai giải thích hình dạng thân cong bằng khí hậu.

---

## 2. Kịch bản Chi tiết từng Cảnh (Scene-by-Scene Script)

<!-- REQUIRED: SCENE_SCRIPT_BLOCKS -->
<!-- RULE: Mọi câu khẳng định dữ kiện phải ghi kèm mã bằng chứng [F-n], nhận định [I-n], giả thuyết [H-n] hoặc giai thoại [U-n]. -->
<!-- RULE: CẤM TUYỆT ĐỐI BỊA ĐẶT TÂM LÝ [RED-03]. Evidence tags are internal, never spoken. -->

### Pha 1 (`PHASE-01`): Shape Hook (`0:00 - 0:08`)

#### Beat `B01` (`0:00 - 0:08` · `8s`: `non_vo=1s`, `VO avail=7s`, `cap=19w`, `script=14w`) — Meet the Flying Banana
- **Tín hiệu hình ảnh (Visual Cue):** `VA-01` (`T1-ARCHIVE`, NARA `1963-02` flightline `H-21C` đặt lớn trong vùng an toàn `y: 260–1320 px`, giữ nguyên tỷ lệ khung ảnh; chú thích rõ `1963`). Cut thoáng cuối beat sang `VF-01` (`UH-1`, ghi công `NARA 127-R-4819`) có nhãn rõ ràng để tương phản thế hệ.
- **Tín hiệu âm thanh (Audio Cue):** Mở bằng pickup nhịp khám phá hàng không nhẹ (`0.6 s`) rồi vào VO ngay; tắt hoàn toàn âm gốc `VF-01`.
- **Lời dẫn (Narration):**
  > Before the Huey filled Vietnam's skies, troops flew in something nicknamed the Flying Banana `[F-01]`.

---

### Pha 2 (`PHASE-02`): The 1961 Arrival (`0:08 - 0:21`)

#### Beat `B02` (`0:08 - 0:21` · `13s`: `non_vo=2s`, `VO avail=11s`, `cap=30w`, `script=26w`) — Saigon, December 1961
- **Tín hiệu hình ảnh (Visual Cue):** `VA-01` (`T1-ARCHIVE`, gắn nhãn `Feb 1963 photo` tách riêng với thẻ UI mốc `Dec 1961 · Saigon`; tùy chọn thay bằng clip `AO-01` nếu kéo sạch ở Tầng 6), lớp đồ họa `03 Editorial UI` (`D-217`) khoanh nhẹ hai cụm cánh quạt đầu–đuôi. Không gán ảnh `1963` là cảnh tàu cập cảng `1961`.
- **Tín hiệu âm thanh (Audio Cue):** Nhịp nhạc giữ sáng gọn, chừa khoảng nhìn `1 s` khi hai cụm cánh quạt được điểm sáng trên đồ họa.
- **Lời dẫn (Narration):**
  > In December nineteen sixty-one, the H-twenty-one Shawnee reached Saigon as one of the war's first transports. `[F-01]` Two main rotors at both ends replaced the tail rotor `[F-01]`.

---

### Pha 3 (`PHASE-03`): Heat & Piston Wall (`0:21 - 0:36`)

#### Beat `B03` (`0:21 - 0:36` · `15s`: `non_vo=2s`, `VO avail=13s`, `cap=36w`, `script=29w`) — Piston limits vs. turbine lift
- **Tín hiệu hình ảnh (Visual Cue):** Giữ nhận diện `H-21` (`VA-01`) nửa đầu beat khi nói về thế hệ động cơ piston, rồi chuyển sang `VF-03` (`T1-ARCHIVE`, `UH-1` bay qua bụi đỏ Lai Khê, `fit: "contain"`) cùng nhãn UI ngắn chuyển thế hệ (`Piston Era` $\rightarrow$ `Gas Turbine`, `D-217`, không bảng số liệu).
- **Tín hiệu âm thanh (Audio Cue):** Một nhịp hẫng nhẹ trước từ `"turbine"`, chuyển màu nhạc hiện đại gọn khi `VF-03` vào khung.
- **Lời dẫn (Narration):**
  > Inside sat a heavy piston engine—an older design that lost power in tropical heat and humidity. `[F-02, F-03]` Soon, lighter turbine helicopters like the Huey changed what crews could lift `[F-03]`.

---

### Pha 4 (`PHASE-04`): Exit & Long-Form Bridge (`0:36 - 0:56`)

#### Beat `B04` (`0:36 - 0:51` · `15s`: `non_vo=2s`, `VO avail=13s`, `cap=36w`, `script=31w`) — June 1964 exit, then wider fleet
- **Tín hiệu hình ảnh (Visual Cue):** `VA-01` callback khi chốt mốc `June 1964` (`F-01`). Sau câu payoff mới mở chuỗi teaser gọn đúng mẫu (`VF-04` `CH-47` $\rightarrow$ `VA-12` mũi `AH-1G` $\rightarrow$ `VA-17` `CH-54`), mỗi hình giữ đủ thời lượng nhìn sạch không flash nhấp nháy.
- **Tín hiệu âm thanh (Audio Cue):** Nhạc mở rộng nhẹ nhàng ở nhịp payoff cuối rồi hạ êm sang đuôi tĩnh `B05`.
- **Lời dẫn (Narration):**
  > By June nineteen sixty-four, the Army had pulled the H-twenty-one from combat in Vietnam. `[F-01]` Yet odd shapes kept arriving—see the full story in The Helicopters of the Vietnam War Explained `[I-01, D-088]`.

#### Beat `B05` (`0:51 - 0:56` · `5s`: `VO=N/A`) — Clean Title Bridge & Sources Tail
- **Tín hiệu hình ảnh (Visual Cue):** Thẻ tựa bản dài **`The Helicopters of the Vietnam War Explained`** + dòng nguồn gọn (`US Army CMH / USMC / NARA / 127-R-4819 CC BY 3.0`), đặt an toàn trong khung `9:16` (lề phải `>= 15%`, đáy `>= 28%`).
- **Tín hiệu âm thanh (Audio Cue):** Nhạc kết êm và fade sạch trước `56.0 s`.
- **Lời dẫn (Narration):** Không có lời.

---

**Bàn giao phần kết và nguồn (`QG-5 -> QG-6`):** Đuôi `B05` (`5 s`) giữ chữ sạch hoàn toàn theo [`03_STYLE_GUIDE.md`](../../../../rules/03_STYLE_GUIDE.md) §1.2 (`y = 238 px` `source-tag`) và ghi công đầy đủ `US National Archives · 127-R-4819` (`CC BY 3.0`) trên `VF-01` & thẻ cuối.

## 2b. Kiểm toán Giả định Khán giả & Độ chuẩn Chứng cứ (`AA-01`..`AA-24`, [GUIDE_VOICEOVER_WRITING §2b](../../../../../../Documentary-System/common/guides/GUIDE_VOICEOVER_WRITING.md))

| Mã `AA-nn` | Vị trí (`Beat / Câu`) | Phát hiện giả định (Kịch bản đang mặc định gì?) | Mức độ (`High` / `Medium` / `Low`) | Đề xuất & Trạng thái xử lý |
| :---: | :---: | :--- | :---: | :--- |
| `AA-01/02` | `B02 / T03` | Thuật ngữ `"tail rotor"` và `"piston engine"` (`B03 / T04`). | `Low` | Đã đi kèm chỉ dẫn đồ họa ngay trên `VA-01` (`D-217`) giúp người xem mới nhìn thấy ngay hai cụm cánh quạt đầu–đuôi và khối piston vs turbine. |
| `AA-07` | `B01, B02` | `VA-01` là ảnh tháng `2/1963`, trong khi lời nói nêu mốc tháng `12/1961`. | `High` | Bắt buộc bàn giao Tầng 6 gắn nhãn tường minh `Photo: Feb 1963 (NARA)` tách riêng với thẻ thời gian `Dec 1961` trên đồ họa UI (`0` gán nhầm ảnh cập cảng). |
| `AA-11/05` | `B01 / T01`, `B03 / T04` | Dễ khiến người nghe tưởng khí hậu làm cong thân `H-21` hoặc là lý do duy nhất rời chiến trường. | `High` | Đã kiểm chặt từng từ: `B01` chỉ đặt câu chuyện *"đến rồi rời sớm"*, `B03` tách rõ giới hạn nhiệt ẩm là một nguyên nhân lịch sử của thế hệ piston, không gán vào dáng cong thân máy. |
| `AA-22/23` | `B01..B05` | Đối khớp bản sạch `05b §3b` (`T01..T07`) và ngân sách `short/04 v1.1`. | `High` | Tổng `100` từ (`<= 121` trần), tất cả câu `<= 17` từ; đã kiểm sạch `check_narration.py` (`11/11 PASS`) & `strip_voice_tags.py`. |

## 3. Rà soát Tiêu chuẩn Cổng QG-5 (Evaluation Matrix)

- [x] `[QG5-CRIT-1]` (`[RULE-05-PASS-LOG]`): Đã ghi đủ Pass A (`114`), Pass B (`109`), Pass C (`100`) ngày `2026-12-14`.
- [x] `[QG5-CRIT-2]` (`AA-23`): Tổng `100` từ @ `165 words/min (effective)` = `36.4 s` thoại tính vs `44.0 s` VO khả dụng (`56.0 s` tổng); giữ phụ thuộc đo take thật (`Eleven v4 Chuck Miller`) & nghe `1x` cho Tầng 6/8.
- [x] `[QG5-CRIT-3]` (`[RULE-05-TAGGING]`, `[RULE-05-LEVEL-FREEZING]`): `100%` câu khẳng định gắn `[F-01..03]`, `[I-01]` đúng `02_SOURCE_DOSSIER.md` (`QG-2 PASS`).
- [x] `[QG5-CRIT-4]` (`[RULE-05-NO-FABRICATION]`): `0` bịa đặt nguyên nhân dáng cong, `0` hướng dẫn thao tác (`[BAN-06]`), `0` bịa tâm lý (`[RED-03]`).
- [x] `[QG5-CRIT-5]` (`[RULE-05-PRONUNCIATION]`): Đã xử lý `H-twenty-one Shawnee`, `Huey`, `Saigon` trong `05b §2`.
- [x] `[QG5-CRIT-6]`: Opening `T01` vào thẳng `Flying Banana` ngay `0–3 s` không mở đầu vòng vo; khớp tiêu đề Short `PACKAGING-LOCKED`.
- [x] `[QG5-CRIT-7]` (`[RULE-05-AI-DELIVERY]`): Đã xác minh `AA-22` parity `0` sai lệch & `strip_voice_tags.py` trên `short/en/05b_VOICE_PRODUCTION.md`.
- [x] `[QG5-CRIT-8]`: Giữ đuôi `5 s` (`B05`) dẫn đúng tựa Long `The Helicopters of the Vietnam War Explained` (`D-088`) & ghi công NARA `127-R-4819`.
- [x] `[QG5-CRIT-9]`: Đã chạy `check_narration.py --lang en` sạch **`11/11 PASS` (`0 REVIEW`)**.
- [x] `[QG5-CRIT-10]`: Hoàn tất bảng `§2b` (`AA-01..24`), đạt trạng thái **`🟢 Pass (QG-5)`** sẵn sàng mở Tầng 6 (`write-storyboard`).
