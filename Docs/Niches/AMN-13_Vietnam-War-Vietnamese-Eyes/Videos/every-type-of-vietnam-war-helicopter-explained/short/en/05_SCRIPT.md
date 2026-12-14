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
- **Quản lý phiên bản (`Versioning`):** `ARTIFACT_VERSION: 1.2` · `UPSTREAM_VERSIONS: 01 v1.1, 02 QG-2 PASS (v1.0), short/03 v1.3 (Title synced & PACKAGING-LOCKED, SRC-609), short/04 v1.1 (🟢 PASS)` · `LAST_VALIDATED: 2026-12-14` *(v1.2 đồng bộ nội bộ từ bản sửa Owner; đang tái kiểm QG-5/QG-7)*
- **Cổng chất lượng:** `QG-5`
- **Trạng thái:** 🟢 Pass (QG-5) *(Idea Stage QG-5 PASS `2026-12-14`; chờ gen audio TTS & kiểm nghe `1x` ở Tầng 8)* <!-- ENUM: "🟡 Draft", "🟢 Pass (QG-5)" -->

- **Packaging revision:** Owner đã xác nhận [`SRC-609`](../../../../Sources.md) đổi tựa chính Short thành **`Before the Huey: Vietnam's Flying Banana`** và cập nhật đồng bộ vào [`../03_DIRECTOR_BLUEPRINT.md`](../03_DIRECTOR_BLUEPRINT.md) (`v1.3`). Giữ Option `3B` `H-21`, title Long và phạm vi `HG-1`.

---

## 1. Nhật ký Ba Lượt Viết & Sàng lọc Nhịp câu (Pass Log & `check_narration.py` Vector)

<!-- REQUIRED: THREE_PASS_LOG_TABLE -->
| Lượt viết (Pass) | Mục tiêu trọng tâm | Số đơn vị lời | Đơn vị/phút nếu dùng | Ngày hoàn thành | Ghi chú thay đổi & Kiểm định |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Pass A: Structure, Meaning & Evidence** | Giữ 4 pha, 5 beat, Option 3B và hai mốc 12/1961, 6/1964; phân biệt hình dáng quan sát được với giới hạn động cơ. | — | — | `2026-12-14` | Không thêm giả thuyết nguyên nhân thân cong; kế thừa F-01..03, I-01 từ bản gốc, chưa tái kiểm dossier. |
| **Pass B: Narrative Craft & Niche Voice** | Hook gọi Flying Banana ngay câu đầu; hình dẫn lời, kể một chuyện độc lập, hóm nhẹ và không quảng cáo giữa payoff. | — | — | `2026-12-14` | Đề xuất title mới; chuyển CTA sang thẻ hình B05. |
| **Pass C: Editorial Refinement & Listening Experience (v1.1 — lịch sử)** | Đồng bộ script, bảng sạch và 7 khối TTS; chạy kiểm toàn bộ validator repo. | `101` | `165 words/min` (`effective`) | `2026-12-14` | Đã kiểm sạch `verify_aa22.py` (`7/7`, `0` mismatch), `strip_voice_tags.py` (`exit 0`), `check_narration.py` (**`11/11 PASS`, `0 REVIEW`**) và đối chứng `F-01..03`/`I-01`; ghi nhận kết quả trước revision; tựa Short đã được Owner chốt theo SRC-609 ở metadata. |
| **Pass C bổ sung — Narrative Flow & Expressive Performance (v1.2)** | Viết lại wording, semantic bridges, phản ứng tự nhiên, dry wit và phương án C; giữ mã T-ID và chứng cứ. | `106` | `165 words/min` (`effective`, tham chiếu) | `2026-12-14` | Đã tích hợp v1.2, đồng bộ `05b v1.2` (`7/7` `AA-22`), chạy `verify_aa22.py` / `strip_voice_tags.py` / `check_narration.py` & chuyển tái kiểm QG-5/QG-7. |

- **Tổng đơn vị lời revision:** `106` từ theo khoảng trắng (mã ghép có dấu nối tính một từ), `7` đơn vị TTS; `5/7` đơn vị đổi wording. Không tính evidence tags và Performance Cue.
- **Thời lượng tham chiếu (`AA-23`):** `38.5 s` lời @ `165 WPM` trong `44 s` cửa sổ VO cộng gộp. Khung thiết kế `56 s` không phải quota cần lấp; giữ mốc Architecture tạm thời, căn lại theo take thật và reverse-sync nếu cần. Không retime giọng, không kéo hình/nhạc để đủ giây. Tiếng cười hoặc khoảng nghỉ trong take làm thay đổi thời lượng thực.
- **Cấu hình voice:** Giữ Chuck Miller / Eleven v4, các thông số đã duyệt trong 05b và một đơn vị TTS riêng theo D-212. Không thay engine, preset hay phương pháp gen. Câu có ellipsis là một đơn vị diễn xuất, không tự tách T-ID.
- **Narrative direction:** Natural Amused Storyteller / Witty Historical Companion. Lời tự nhiên trước tag; nối câu bằng ý nghĩa, phản ứng, tương phản, callback. Hóm nhẹ từ hình dáng và nickname, không pha trò về nạn nhân, thương vong, cứu hộ hoặc khó khăn con người.
- **Phương án C:** Performance Cue nằm ngoài lời dẫn; thử `[chuckles]` trong audition riêng với cùng wording, so với take không cười. Chỉ dùng tag trong 05b production sau khi được nghe duyệt và allowlist/validator chấp nhận; nếu không, dùng nét amused theo tag hợp lệ. Không nhúng tag vào narration hoặc phụ đề. Không ép quota tiếng cười.
- **Cold read / expressive read:** Đọc liền toàn bộ narration không nhìn mã beat hay evidence; kiểm câu nối, ý dẫn–đáp, khả năng diễn xuất; sau đó nghe nguyên beat khi có take. Không dùng kết quả kỹ thuật thay cho chất lượng kể chuyện.
- **Phạm vi:** Giữ nguyên title đã khóa, HG-1, beat, evidence tags và phạm vi phi thao tác. Chỉ sửa lời dẫn và chỉ đạo diễn xuất; Visual/Audio Cue giữ như bản nguồn và cần đối chiếu lại với Storyboard hiện hành. Không tự mở lại quyết định upstream.

---

## 2. Kịch bản Chi tiết từng Cảnh (Scene-by-Scene Script)

<!-- REQUIRED: SCENE_SCRIPT_BLOCKS -->
<!-- RULE: Mọi câu khẳng định dữ kiện phải ghi kèm mã bằng chứng [F-n], nhận định [I-n], giả thuyết [H-n] hoặc giai thoại [U-n]. -->
<!-- RULE: CẤM TUYỆT ĐỐI BỊA ĐẶT TÂM LÝ [RED-03]. Evidence tags are internal, never spoken. -->

### Pha 1 (`PHASE-01`): Shape Hook (`0:00 - 0:08`)

#### Beat `B01` (`0:00 - 0:08` · `8s`: `non_vo=1s`, `VO avail=7s`, `cap=19w`, `script=18w`) — Meet the Flying Banana
- **Tín hiệu hình ảnh (Visual Cue):** `VA-32` (`T1-ARCHIVE`, U.S. Army `1963-02-01` *Spatial Reveal* mở từ đường cong thân chữ U tràn trọn `1080 px` bề ngang vùng an toàn `y: 285–1185 px`, giữ nguyên tỷ lệ khung ảnh; tách riêng ghi công `1963`). Giữ nguyên hình dáng `H-21` suốt beat mở không cắt sang `Huey`.
- **Tín hiệu âm thanh (Audio Cue):** Vào VO gần như ngay trên hình H-21; pickup nhạc khám phá nhẹ chạy dưới câu đầu, không chờ intro.
- **Lời dẫn (Narration):**
  > Meet the Flying Banana, an early American troop transport in Vietnam... and yes, the nickname makes perfect sense. `[F-01]`
- **Chỉ đạo diễn xuất (Performance Cue — không đọc):** T01 (lightly amused): một nụ cười nghe được ở “the nickname makes perfect sense”, thử phương án C có chuckle nhỏ trước “and yes” nhưng không kéo hook. Không cười lớn.

---

### Pha 2 (`PHASE-02`): The 1961 Arrival (`0:08 - 0:21`)

#### Beat `B02` (`0:08 - 0:21` · `13s`: `non_vo=2s`, `VO avail=11s`, `cap=30w`, `script=28w`) — Saigon, December 1961
- **Tín hiệu hình ảnh (Visual Cue):** `VA-01` (`T1-ARCHIVE`, gắn nhãn `Feb 1963 photo` tách riêng với thẻ UI mốc `Dec 1961 · Saigon`; chủ động rà clip đúng mẫu `AO-01 LC-47746a` trước khóa storyboard, chỉ thay nếu kiểm được khung, bối cảnh và quyền; nếu không, giữ ảnh thật có nhãn), lớp đồ họa `03 Editorial UI` (`D-217`) khoanh nhẹ hai cụm cánh quạt đầu–đuôi. Không gán ảnh `1963` là cảnh tàu cập cảng `1961`.
- **Tín hiệu âm thanh (Audio Cue):** Nhịp nhạc giữ sáng gọn, chừa khoảng nhìn `1 s` khi hai cụm cánh quạt được điểm sáng trên đồ họa.
- **Lời dẫn (Narration):**
  > In December nineteen sixty-one, H-twenty-one Shawnees arrived in Saigon with two American Army helicopter companies. `[F-01]`
  > Notice that curved body and those two enormous rotors, one at each end. `[F-01]`
- **Chỉ đạo diễn xuất (Performance Cue — không đọc):** T02 (storytelling): tiếp nối hook bằng mốc lịch sử; T03 (observant): dẫn mắt theo thân và hai rotor, không ngắt thành danh sách thông số.

---

### Pha 3 (`PHASE-03`): Heat & Piston Wall (`0:21 - 0:36`)

#### Beat `B03` (`0:21 - 0:36` · `15s`: `non_vo=2s`, `VO avail=13s`, `cap=36w`, `script=32w`) — Piston limits vs. turbine lift
- **Tín hiệu hình ảnh (Visual Cue):** Giữ nhận diện `H-21` (`VA-01`) nửa đầu beat khi nói về thế hệ động cơ piston, rồi chuyển sang `VF-03` (`T1-ARCHIVE`, `UH-1` bay qua bụi đỏ Lai Khê, `fit: "contain"`) cùng nhãn UI ngắn chuyển thế hệ (`Piston Era` $\rightarrow$ `Gas Turbine`, `D-217`, không bảng số liệu).
- **Tín hiệu âm thanh (Audio Cue):** Một nhịp hẫng nhẹ trước từ `"turbine"`, chuyển màu nhạc hiện đại gọn khi `VF-03` vào khung.
- **Lời dẫn (Narration):**
  > But beneath that unusual shape was a heavy piston engine that struggled in Vietnam's tropical heat. `[F-01, F-02, F-03]`
  > The Huey's lighter turbine offered more power for its weight, a real advantage in that heat. `[F-03]`
- **Chỉ đạo diễn xuất (Performance Cue — không đọc):** T04–05 (conversational): đổi kỳ vọng ở “But beneath”; nhấn tương phản piston/turbine, không hàm ý đây là nguyên nhân thân cong hoặc nguyên nhân duy nhất của việc rút H-21.

---

### Pha 4 (`PHASE-04`): Exit & Long-Form Bridge (`0:36 - 0:56`)

#### Beat `B04` (`0:36 - 0:51` · `15s`: `non_vo=2s`, `VO avail=13s`, `cap=36w`, `script=28w`) — June 1964 exit, then wider fleet
- **Tín hiệu hình ảnh (Visual Cue):** `VA-01` callback khi chốt mốc `June 1964` (`F-01`). Sau câu payoff mới mở chuỗi teaser gọn đúng mẫu (`VF-04` `CH-47` $\rightarrow$ `VA-12` mũi `AH-1G` $\rightarrow$ `VA-29` `CH-54` bụng rỗng), mỗi hình giữ trọn `1080 px` bề ngang sạch không flash nhấp nháy.
- **Tín hiệu âm thanh (Audio Cue):** Nhạc mở rộng nhẹ nhàng ở câu kết câu chuyện; không đọc lại title Long hay tăng giọng quảng cáo; hạ êm sang đuôi tĩnh `B05`.
- **Lời dẫn (Narration):**
  > By June nineteen sixty-four, the American Army had withdrawn the H-twenty-one from combat in Vietnam. `[F-01]`
  > The Banana's chapter was over, but Vietnam's helicopter story was just getting started. `[I-01]`
- **Chỉ đạo diễn xuất (Performance Cue — không đọc):** T06 (measured): mốc lịch sử rõ; T07 (warmly): payoff và mở rộng nhẹ, không quảng cáo. Không thêm tiếng cười ở câu rút khỏi tác chiến.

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
| `AA-11/05` | `B01 / T01`, `B03 / T04` | Dễ khiến người nghe tưởng khí hậu làm cong thân `H-21` hoặc là lý do duy nhất rời chiến trường. | `High` | B01 chỉ nhận diện chiếc H-21; B03 mô tả giới hạn động cơ, không gán nguyên nhân cho thân cong hoặc khẳng định đây là nguyên nhân duy nhất rút khỏi tác chiến. Title Before the Huey... đã được Owner chốt theo SRC-609; giữ nguyên. |
| `AA-22/23` | `B01..B05` | Parity script, bảng sạch và TTS; thời lượng. | `High` | v1.2: `7/7` đơn vị đọc, `106` từ; đã đồng bộ `05b v1.2` + `06 v1.8` + `06b v1.3` và chạy sạch validator repo; chờ gen & đo take thật sau HG-2. |

## 3. Rà soát Tiêu chuẩn Cổng QG-5 (Evaluation Matrix)

- [ ] `[QG5-CRIT-1]` — Ghi lịch sử A/B/C và v1.2; đếm cục bộ `106` từ / `7` đơn vị, giữ schema.
- [ ] `[QG5-CRIT-2]` — Ước tính `38.5s` @ `165 WPM`; mọi beat nằm trong cap chữ theo tách khoảng trắng. Chờ đo take thật, kể cả tiếng cười và nhịp nghỉ.
- [ ] `[QG5-CRIT-3]` — Giữ mã chứng cứ từng câu theo nguồn v1.1; đối chiếu lại wording và phạm vi với Source Dossier trước nghiệm thu, không tự xác nhận nguồn.
- [ ] `[QG5-CRIT-4]` — Không bịa lời trích, tâm lý, quy trình vận hành hay nguyên nhân thiết kế; kiểm lại ranh giới lịch sử và sắc thái nhân văn.
- [ ] `[QG5-CRIT-5]` — Giữ từ điển phát âm và cấu hình 05b; nghe take thật và tên riêng.
- [ ] `[QG5-CRIT-6]` — Hook–payoff và callback giữ title/HG-1 đã khóa; Owner nghe và duyệt tính tự nhiên, duyên dáng.
- [ ] `[QG5-CRIT-7]` — Đồng bộ `05b §3b/§4` theo đúng `7` T-ID; chạy `verify_aa22.py`, `strip_voice_tags.py`; audition riêng tag mới, không sửa preset.
- [ ] `[QG5-CRIT-8]` — Giữ thẻ nguồn và đuôi không thoại; đối chiếu Storyboard/Audio Design, phụ đề, timing và quyền tài sản hiện hành.
- [ ] `[QG5-CRIT-9]` — Chạy `check_narration.py --lang en`; đọc liền bản sạch và expressive read, review ngắt câu và semantic bridges (không dùng số lượng từ nối làm thước đo).
- [ ] `[QG5-CRIT-10]` — Rà AA-01..24, nghe nguyên beat/sequence sau TTS và revalidate QG-5. Không kế thừa PASS của v1.1 cho revision này.

### 3b. Handoff Narrative Flow & Expressive Performance (v1.2)

| Beat | T-ID (giữ thứ tự) | Đơn vị lời (ước tính) | Cap nguồn | VO ước tính |
| :---: | :---: | ---: | ---: | ---: |
| `B01` | `T01` | 18 | 19 | 6.5 s |
| `B02` | `T02..T03` | 28 | 30 | 10.2 s |
| `B03` | `T04..T05` | 32 | 36 | 11.6 s |
| `B04` | `T06..T07` | 28 | 36 | 10.2 s |

**Tổng:** `7` đơn vị đọc, `106` từ, `38.5s` ước tính. Kiểm đếm theo khoảng trắng; chưa đo audio và chưa xác nhận toàn bộ điều kiện thời gian thực.

**Audition C ưu tiên — T01 (B01), chỉ copy thử riêng khi Owner audition, không phải narration chính:**

```audition
[lightly amused] Meet the Flying Banana, an early American troop transport in Vietnam... [chuckles] and yes, the nickname makes perfect sense.
```

Nếu tiếng cười làm chậm hook hoặc không tự nhiên, chọn take chỉ `[lightly amused]` với cùng wording; không đổi preset. B05 vẫn là thẻ hình không thoại.

**Bàn giao:** `v1.2` đã được tích hợp từ bản sửa của Owner, tái sinh `05b_VOICE_PRODUCTION.md v1.2` (`7/7` câu, tách riêng Audition C `[chuckles]`), và đồng bộ sang `06 v1.8` / `06b v1.3` / preview trước tái kiểm độc lập QG-5 & QG-7.
