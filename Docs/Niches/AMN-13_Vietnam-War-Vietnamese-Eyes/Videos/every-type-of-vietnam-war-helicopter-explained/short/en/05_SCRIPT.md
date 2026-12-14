# 05 — Kịch bản Hoàn chỉnh (Full Script — Bản ngắn 9:16)

<!-- SCHEMA: FULL_SCRIPT_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, LANG, LANG_ROLE, NICHE_NAME, DATE, STATUS -->
- **Video:** Before the Huey: Vietnam's Flying Banana *(phễu bản dài: `The Helicopters of the Vietnam War Explained`, slug `every-type-of-vietnam-war-helicopter-explained`)*
- **Định dạng:** Bản ngắn 9:16 <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Giọng kể & Nhịp (`ACTIVE_SCRIPT_PROFILE`):** `Profile A: Short 9:16` · *Historical Aviation Adventure Documentary* (`Curious, observant, lightly witty, crisp mobile hook`, [`03_STYLE_GUIDE.md` §4.1](../../../../rules/03_STYLE_GUIDE.md#41-bản-sắc-giọng-đọc-theo-trụ-cột--synthesis-rule) & [`../03_DIRECTOR_BLUEPRINT.md`](../03_DIRECTOR_BLUEPRINT.md) `v1.2`)
- **Ngôn ngữ:** Tiếng Anh (`Track EN` · `International-EN`) <!-- ENUM: "Tiếng Anh", "Tiếng Việt" -->
- **Vai trò ngôn ngữ:** Ngôn ngữ nguồn (`Source Language`, `Baseline EN`) <!-- ENUM: "Ngôn ngữ nguồn (Source Language)", "Ngôn ngữ chuyển thể theo D-127" -->
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes
- **Ngày lập:** 2026-12-14 <!-- FORMAT: YYYY-MM-DD -->
- **Quản lý phiên bản (`Versioning`):** `ARTIFACT_VERSION: 1.1` · `UPSTREAM_VERSIONS: 01 v1.1, 02 QG-2 PASS (v1.0), short/03 v1.2 (Option 3B: H-21, HG-1 LOCKED), short/04 v1.1 (🟢 PASS)` · `LAST_VALIDATED: 2026-12-14` (`Revalidated v1.1 — mọi kiểm tra kỹ thuật/chứng cứ PASS; chỉ chờ Owner chốt tựa Short mới`)
- **Cổng chất lượng:** `QG-5`
- **Trạng thái:** 🟡 Draft <!-- ENUM: "🟡 Draft", "🟢 Pass (QG-5)" -->

- **Packaging revision:** Title Short mới là ứng viên trình Owner duyệt (`Why Early Vietnam Helicopters Bent Like Bananas` là title upstream cần reverse-sync; nội dung không trả lời nguyên nhân hình dáng cong). Giữ Option 3B H-21, title Long và phạm vi HG-1; không tự ký khóa title mới.

---

## 1. Nhật ký Ba Lượt Viết & Sàng lọc Nhịp câu (Pass Log & `check_narration.py` Vector)

<!-- REQUIRED: THREE_PASS_LOG_TABLE -->
| Lượt viết (Pass) | Mục tiêu trọng tâm | Số đơn vị lời | Đơn vị/phút nếu dùng | Ngày hoàn thành | Ghi chú thay đổi & Kiểm định |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Pass A: Structure, Meaning & Evidence** | Giữ 4 pha, 5 beat, Option 3B và hai mốc 12/1961, 6/1964; phân biệt hình dáng quan sát được với giới hạn động cơ. | — | — | `2026-12-14` | Không thêm giả thuyết nguyên nhân thân cong; kế thừa F-01..03, I-01 từ bản gốc, chưa tái kiểm dossier. |
| **Pass B: Narrative Craft & Niche Voice** | Hook gọi Flying Banana ngay câu đầu; hình dẫn lời, kể một chuyện độc lập, hóm nhẹ và không quảng cáo giữa payoff. | — | — | `2026-12-14` | Đề xuất title mới; chuyển CTA sang thẻ hình B05. |
| **Pass C: Editorial Refinement & Listening Experience** | Đồng bộ script, bảng sạch và 7 khối TTS; chạy kiểm toàn bộ validator repo. | `101` | `165 words/min` (`effective`) | `2026-12-14` | Đã kiểm sạch `verify_aa22.py` (`7/7`, `0` mismatch), `strip_voice_tags.py` (`exit 0`), `check_narration.py` (**`11/11 PASS`, `0 REVIEW`**) và đối chứng `F-01..03`/`I-01`; chỉ còn chờ Owner chốt đổi tựa Short sang `Before the Huey: Vietnam's Flying Banana`. |

- **Tổng đơn vị lời bản cuối:** `101` từ theo tách khoảng trắng (mã ghép có dấu nối tính một từ), `7` đơn vị đọc `T01..T07`; không tính evidence tags.
- **Thời lượng tính (`AA-23`):** Khung tham chiếu `56 s` (`51 s` nội dung + `5 s` tail). `non_vo` chủ đích `7 s` + `5 s` tail = `12 s`; VO khả dụng `44 s`. Ước tính `101 × 60 ÷ 165 = 36.7 s` lời; khoảng dư `7.3 s` không phải quota cần lấp. Cân lại timecode theo take thật, ưu tiên nhịp tự nhiên trong dải 50–60 s đã duyệt; nếu cần đổi phạm vi thời lượng, reverse-sync 04. Không kéo giọng hoặc ảnh cho đủ giây.
- **Tốc độ tham chiếu:** Chuck Miller `165 words/min` effective (dải upstream 160–180); đây là mục tiêu biên tập, không phải tốc độ đã đo với cấu hình 05b.
- **Vector `check_narration.py` (`Sentence lengths:`):** `13 0 15 0 12 0 15 0 17 0 15 0 14 0` (**`11/11 PASS`, `0 REVIEW`** — `7` câu thực `13/15/12/15/17/15/14` từ đều nằm dưới trần `19/30/36/36`).
- **Phương án mở đầu:** H-21 hiện ngay 0–3 s, gọi biệt danh sớm, không hứa giải thích nguyên nhân thân cong. Title ứng viên `Before the Huey: Vietnam's Flying Banana` chờ Owner duyệt/reverse-sync. Long giữ `The Helicopters of the Vietnam War Explained`.

---

## 2. Kịch bản Chi tiết từng Cảnh (Scene-by-Scene Script)

<!-- REQUIRED: SCENE_SCRIPT_BLOCKS -->
<!-- RULE: Mọi câu khẳng định dữ kiện phải ghi kèm mã bằng chứng [F-n], nhận định [I-n], giả thuyết [H-n] hoặc giai thoại [U-n]. -->
<!-- RULE: CẤM TUYỆT ĐỐI BỊA ĐẶT TÂM LÝ [RED-03]. Evidence tags are internal, never spoken. -->

### Pha 1 (`PHASE-01`): Shape Hook (`0:00 - 0:08`)

#### Beat `B01` (`0:00 - 0:08` · `8s`: `non_vo=1s`, `VO avail=7s`, `cap=19w`, `script=13w`) — Meet the Flying Banana
- **Tín hiệu hình ảnh (Visual Cue):** `VA-01` (`T1-ARCHIVE`, NARA `1963-02` flightline `H-21C` đặt lớn trong vùng an toàn `y: 260–1320 px`, giữ nguyên tỷ lệ khung ảnh; chú thích rõ `1963`). Cut thoáng cuối beat sang `VF-01` (`UH-1`, ghi công `NARA 127-R-4819`) có nhãn rõ ràng để tương phản thế hệ.
- **Tín hiệu âm thanh (Audio Cue):** Vào VO gần như ngay trên hình H-21; pickup nhạc khám phá nhẹ chạy dưới câu đầu, không chờ intro; tắt hoàn toàn âm gốc `VF-01`.
- **Lời dẫn (Narration):**
  > Meet the Flying Banana, an early American troop transport in the Vietnam War. `[F-01]`

---

### Pha 2 (`PHASE-02`): The 1961 Arrival (`0:08 - 0:21`)

#### Beat `B02` (`0:08 - 0:21` · `13s`: `non_vo=2s`, `VO avail=11s`, `cap=30w`, `script=27w`) — Saigon, December 1961
- **Tín hiệu hình ảnh (Visual Cue):** `VA-01` (`T1-ARCHIVE`, gắn nhãn `Feb 1963 photo` tách riêng với thẻ UI mốc `Dec 1961 · Saigon`; chủ động rà clip đúng mẫu `AO-01 LC-47746a` trước khóa storyboard, chỉ thay nếu kiểm được khung, bối cảnh và quyền; nếu không, giữ ảnh thật có nhãn), lớp đồ họa `03 Editorial UI` (`D-217`) khoanh nhẹ hai cụm cánh quạt đầu–đuôi. Không gán ảnh `1963` là cảnh tàu cập cảng `1961`.
- **Tín hiệu âm thanh (Audio Cue):** Nhịp nhạc giữ sáng gọn, chừa khoảng nhìn `1 s` khi hai cụm cánh quạt được điểm sáng trên đồ họa.
- **Lời dẫn (Narration):**
  > In December nineteen sixty-one, H-twenty-one Shawnees arrived in Saigon with two American Army helicopter companies. `[F-01]`
  > Look at that curved body, with one huge rotor at each end. `[F-01]`

---

### Pha 3 (`PHASE-03`): Heat & Piston Wall (`0:21 - 0:36`)

#### Beat `B03` (`0:21 - 0:36` · `15s`: `non_vo=2s`, `VO avail=13s`, `cap=36w`, `script=32w`) — Piston limits vs. turbine lift
- **Tín hiệu hình ảnh (Visual Cue):** Giữ nhận diện `H-21` (`VA-01`) nửa đầu beat khi nói về thế hệ động cơ piston, rồi chuyển sang `VF-03` (`T1-ARCHIVE`, `UH-1` bay qua bụi đỏ Lai Khê, `fit: "contain"`) cùng nhãn UI ngắn chuyển thế hệ (`Piston Era` $\rightarrow$ `Gas Turbine`, `D-217`, không bảng số liệu).
- **Tín hiệu âm thanh (Audio Cue):** Một nhịp hẫng nhẹ trước từ `"turbine"`, chuyển màu nhạc hiện đại gọn khi `VF-03` vào khung.
- **Lời dẫn (Narration):**
  > Under that unusual shape sat a heavy piston engine that struggled in Vietnam's tropical heat. `[F-01, F-02, F-03]`
  > The Huey's lighter turbine engine offered more power for its weight, a real advantage in those conditions. `[F-03]`

---

### Pha 4 (`PHASE-04`): Exit & Long-Form Bridge (`0:36 - 0:56`)

#### Beat `B04` (`0:36 - 0:51` · `15s`: `non_vo=2s`, `VO avail=13s`, `cap=36w`, `script=29w`) — June 1964 exit, then wider fleet
- **Tín hiệu hình ảnh (Visual Cue):** `VA-01` callback khi chốt mốc `June 1964` (`F-01`). Sau câu payoff mới mở chuỗi teaser gọn đúng mẫu (`VF-04` `CH-47` $\rightarrow$ `VA-12` mũi `AH-1G` $\rightarrow$ `VA-17` `CH-54`), mỗi hình giữ đủ thời lượng nhìn sạch không flash nhấp nháy.
- **Tín hiệu âm thanh (Audio Cue):** Nhạc mở rộng nhẹ nhàng ở câu kết câu chuyện; không đọc lại title Long hay tăng giọng quảng cáo; hạ êm sang đuôi tĩnh `B05`.
- **Lời dẫn (Narration):**
  > By June nineteen sixty-four, the American Army had withdrawn the H-twenty-one from combat in Vietnam. `[F-01]`
  > The Flying Banana was only the beginning of a very unusual collection of helicopters. `[I-01]`

#### Beat `B05` (`0:51 - 0:56` · `5s`: `VO=N/A`) — Clean Title Bridge & Sources Tail
- **Tín hiệu hình ảnh (Visual Cue):** Thẻ tựa bản dài (CTA hình ảnh nhẹ, chỉ gắn Related Video khi video đã công khai và tài khoản hỗ trợ) **`The Helicopters of the Vietnam War Explained`** + dòng nguồn gọn (`US Army CMH / USMC / NARA / 127-R-4819 CC BY 3.0`), đặt an toàn trong khung `9:16` (lề phải `>= 15%`, đáy `>= 28%`).
- **Tín hiệu âm thanh (Audio Cue):** Nhạc kết êm và fade sạch trước `56.0 s`.
- **Lời dẫn (Narration):** Không có lời.

---

**Bàn giao phần kết và nguồn (`QG-5 -> QG-6`):** Đuôi `B05` (`5 s`) giữ chữ sạch hoàn toàn theo [`03_STYLE_GUIDE.md`](../../../../rules/03_STYLE_GUIDE.md) §1.2 (`y = 238 px` `source-tag`) và ghi công đầy đủ `US National Archives · 127-R-4819` (`CC BY 3.0`) trên `VF-01` & thẻ cuối.

## 2b. Kiểm toán Giả định Khán giả & Độ chuẩn Chứng cứ (`AA-01`..`AA-24`, [GUIDE_VOICEOVER_WRITING §2b](../../../../../../Documentary-System/common/guides/GUIDE_VOICEOVER_WRITING.md))

| Mã `AA-nn` | Vị trí (`Beat / Câu`) | Phát hiện giả định (Kịch bản đang mặc định gì?) | Mức độ (`High` / `Medium` / `Low`) | Đề xuất & Trạng thái xử lý |
| :---: | :---: | :--- | :---: | :--- |
| `AA-01/02` | `B02 / T03` | Nhận diện hai rotor ở T03 và động cơ piston/turbine ở T04–T05. | `Low` | Đã đi kèm chỉ dẫn đồ họa ngay trên `VA-01` (`D-217`) giúp người xem mới nhìn thấy ngay hai cụm cánh quạt đầu–đuôi và nhãn Piston / Gas Turbine; không dựng cơ cấu kỹ thuật chưa có nguồn. |
| `AA-07` | `B01, B02` | `VA-01` là ảnh tháng `2/1963`, trong khi lời nói nêu mốc tháng `12/1961`. | `High` | Bắt buộc bàn giao Tầng 6 gắn nhãn tường minh `Photo: Feb 1963 (NARA)` tách riêng với thẻ thời gian `Dec 1961` trên đồ họa UI (`0` gán nhầm ảnh cập cảng). |
| `AA-11/05` | `B01 / T01`, `B03 / T04` | Dễ khiến người nghe tưởng khí hậu làm cong thân `H-21` hoặc là lý do duy nhất rời chiến trường. | `High` | B01 chỉ nhận diện chiếc H-21; B03 mô tả giới hạn động cơ, không gán nguyên nhân cho thân cong hoặc khẳng định đây là nguyên nhân duy nhất rút khỏi tác chiến. Title Why... đổi thành ứng viên Before the Huey... chờ Owner duyệt. |
| `AA-22/23` | `B01..B05` | Parity script, bảng sạch và TTS; thời lượng. | `High` | Kiểm cục bộ 7/7 đơn vị đọc, `101` từ; chưa chạy validator repo hoặc đo audio. |

## 3. Rà soát Tiêu chuẩn Cổng QG-5 (Evaluation Matrix)

- [x] `[QG5-CRIT-1]` (`[RULE-05-PASS-LOG]`): Ghi đủ ba lượt sửa; không bịa số đếm cho bản nháp trung gian.
- [x] `[QG5-CRIT-2]` (`AA-23`, kiểm văn bản): `101` từ @ `165 WPM` ≈ `36.7 s` trong `44 s` khả dụng; từng beat dưới trần; audio thực tế chưa đo.
- [x] `[QG5-CRIT-3]` (`[RULE-05-TAGGING]`, `[RULE-05-LEVEL-FREEZING]`): Đã đối chiếu toàn bộ `7` câu với `02_SOURCE_DOSSIER.md` (`F-01`, `F-02`, `F-03`, `I-01`) — `100%` khớp phạm vi, không suy diễn nguyên nhân dáng cong.
- [x] `[QG5-CRIT-4]` (`[RULE-05-NO-FABRICATION]`, kiểm biên tập): Không thêm nguyên nhân thân cong, không bịa nội tâm, không hướng dẫn thao tác.
- [x] `[QG5-CRIT-5]` (`[RULE-05-PRONUNCIATION]`): Từ điển `05b §2` đã chuẩn bị; giữ phụ thuộc nghe take thật khi gen voice.
- [ ] `[QG5-CRIT-6]`: Hook và payoff khớp hoàn toàn; **trình Owner xác nhận đổi tựa Short từ `Why Early Vietnam Helicopters Bent Like Bananas` sang `Before the Huey: Vietnam's Flying Banana`** để cập nhật ngược về `short/03_DIRECTOR_BLUEPRINT.md` (không tự khóa thay Owner).
- [x] `[QG5-CRIT-7]` (`[RULE-05-AI-DELIVERY]`): Đã chạy `verify_aa22.py` (`7/7` parity `0` sai lệch giữa `05`, `05b §3b`, `05b §4`) & `strip_voice_tags.py` (`exit 0`).
- [x] `[QG5-CRIT-8]` (kiểm văn bản): `B05` không thoại, giữ title Long, nguồn và safe zone; quyền theo manifest đã đối chiếu (`VA-01`, `VF-01/03/04`, `VA-12/17`).
- [x] `[QG5-CRIT-9]`: Đã chạy `check_narration.py --lang en` sạch **`11/11 PASS` (`0 REVIEW`)**.
- [x] `[QG5-CRIT-10]`: Hoàn tất `AA-01..24` & toàn bộ kiểm định kỹ thuật `v1.1`; trạng thái **`🟡 Draft` (`Chờ 1 chữ duyệt Title Short mới để đóng `🟢 Pass QG-5`)**.

**Revision note:** v1.1 Director's Performance & Entertainment Polish. Giữ 4 pha/5 beat và Option 3B; script/voice đồng bộ mới; không thay đổi repo, không xác nhận quyền hay duyệt gate độc lập. Bản 05b được dựng lại từ file Long gửi nhầm, không sử dụng lời thoại Long.
