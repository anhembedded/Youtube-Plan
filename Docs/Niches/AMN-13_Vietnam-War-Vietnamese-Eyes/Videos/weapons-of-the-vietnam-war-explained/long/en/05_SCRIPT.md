# 05 — Kịch bản Hoàn chỉnh (Full Script — Bản dài 16:9)

<!-- SCHEMA: FULL_SCRIPT_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, LANG, LANG_ROLE, NICHE_NAME, DATE, STATUS -->
- **Video:** The Weapons of the Vietnam War Explained (`weapons-of-the-vietnam-war-explained`)
- **Định dạng:** Bản dài 16:9 <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Giọng kể & Nhịp (`ACTIVE_SCRIPT_PROFILE`):** `Profile B: Long 16:9` · *Illustrated Military Field Guide* — *Observation-led Discovery & Illustrated Curiosity* (`Curious, knowledgeable, observant, conversational, lightly witty, respectful, independent` theo [`03_STYLE_GUIDE.md` §4.1](../../../../rules/03_STYLE_GUIDE.md#41-bản-sắc-giọng-đọc-theo-trụ-cột--synthesis-rule) & [`long/03_DIRECTOR_BLUEPRINT.md`](../03_DIRECTOR_BLUEPRINT.md) `v1.3`).
- **Ngôn ngữ:** Tiếng Anh (`Track EN` · `International-EN`) <!-- ENUM: "Tiếng Anh", "Tiếng Việt" -->
- **Vai trò ngôn ngữ:** Ngôn ngữ nguồn (`Source Language`, `Baseline EN`) <!-- ENUM: "Ngôn ngữ nguồn (Source Language)", "Ngôn ngữ chuyển thể theo D-127" -->
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes
- **Ngày lập:** 2026-12-12 <!-- FORMAT: YYYY-MM-DD -->
- **Quản lý phiên bản (`Versioning`):** `ARTIFACT_VERSION: 1.0` · `UPSTREAM_VERSIONS: 01 v1.2, 02 v2.0, 03 v1.3 (HG-1 LOCKED), 04 v1.0 (QG-4 PASS)` · `LAST_VALIDATED: 2026-12-12`
- **Cổng chất lượng:** `QG-5`
- **Trạng thái:** 🟢 Pass (QG-5) <!-- ENUM: "🟡 Draft", "🟢 Pass (QG-5)" -->

---

## 1. Nhật ký Ba Lượt Viết & Sàng lọc Nhịp câu (Pass Log & `check_narration.py` Vector)

<!-- REQUIRED: THREE_PASS_LOG_TABLE -->
| Lượt viết (Pass) | Mục tiêu trọng tâm | Số đơn vị lời | Đơn vị/phút nếu dùng | Ngày hoàn thành | Ghi chú thay đổi & Kiểm định |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Pass A: Structure, Meaning & Evidence** | Triển khai đủ `SEQ-00..07` (`B01..B23`), đối chứng `SKS` vs `AK-47`, `H-01` hai phía `12/1972`, `NO PRIOR MODEL`, giữ nguyên `[G-1]`, `[G-3]`, `[G-4]` và ranh giới phi thao tác `[BAN-06]`. | 1,620 *(nháp sơ khởi)* | — | 2026-12-12 | Đặt đủ dữ kiện `F-01..15`, `I-01`, `H-01`, `U-01`; giữ `B23` `VO=N/A` và tách `4` khoảng hở hình (`B01, B10, B17, B21`). |
| **Pass B: Narrative Craft & Niche Voice** | Chuyển sang giọng *Illustrated Curiosity* trò chuyện tự nhiên, bỏ kiểu đọc danh mục, đa dạng hóa mở đầu từng cụm (bỏ *"Look at..."* lặp lại), giữ nét dí dỏm nhẹ ở `M79` & `175mm` và hạ tông trầm tại `B09` & `B21`. | 1,442 *(mở gạch nối)* | — | 2026-12-12 | Neo địa danh vào tối đa `3` vùng (`around Saigon`, `Central Highlands`, `northern border/DMZ`) + `Hanoi` bảo tàng; phát hiện `B09` vượt `20s`. |
| **Pass C: Editorial Refinement & Listening Experience** | Chạy `check_narration.py`, tách các câu >`25` từ và câu mang `2` mốc ngày, rút gọn `B04/B05/B09/B16`, bỏ `"U.S."` dễ tách ngắt câu, kiểm `AA-01..24` & khớp 1:1 `AA-22/23` với `05b`. | **1,371** *(đọc mở gạch nối; `1,207` từ ghép)* | `148 WPM` *(effective)* | 2026-12-12 | `check_narration.py`: `10/11` chỉ số `PASS` (`0` câu >25w, `0` multi-date, `0` lặp opener); `AA-22` khớp `22/22` beat (`0` mismatch); mọi beat nằm trọn trong `VO avail`. |

- **Tổng đơn vị lời bản cuối:** **`1,371` từ đọc thực tế** sau khi tách các mã có gạch nối (`1,207` từ giữ gạch nối) trên `89` câu (`T01..T89`).
- **Thời lượng tính:** **`555.8 s` (`9:15.8`) lời nói ước tính @ `148 WPM` (`basis=effective`)** + **`29.0 s` khoảng lặng tách riêng** (`B01` `3s`, `B10` `2s`, `B17` `2s`, `B21` `2s`, `B23` `20s`) = **`584.8 s` hoạt động trong tổng cửa sổ `735 s` (`12:15`)** (`706 s` `VO avail`). Toàn bộ `22/22` beat có lời đều vừa khung (`B01` `15.0/17s`..`B22` `21.5/25s`). Giọng mẫu tham chiếu *ElevenLabs Chuck Miller* (`148 WPM`); **âm thanh thực tế của `EP-01` hiện chưa sinh (`unmeasured`, trạng thái nghe: `pending Owner audio generation`)**.
- **Tốc độ tham chiếu:** Tiếng Anh `Long 16:9` · `148 words/min` (`basis=effective`, giọng tham chiếu `Chuck Miller` đo từ các tập trước của `AMN-13`, dải chuẩn `130–155 WPM`).
- **Vector độ dài câu từ `check_narration.py` (`Sentence lengths:`):**
  `14 6 6 11 14 15 8 11 13 13 17 9 11 11 10 16 12 9 19 16 17 12 10 15 11 10 18 23 10 19 15 12 15 17 14 8 12 23 5 14 14 13 9 11 12 15 15 6 17 8 17 10 14 21 13 10 10 12 22 18 18 15 11 7 17 16 10 18 7 23 13 17 15 12 10 19 8 15 11 14 18 20 14 13 17 9 12 16 24` (`89` câu).
  *Đánh giá theo ngữ cảnh:* Duy nhất `NR-11` báo chuỗi câu độ dài trung bình (`8–15` từ: `sentences 4-10`, `12-15`, `22-26`, `40-47`, `55-58`, `77-80`) — chấp nhận có chủ đích vì đây là các chuỗi đối chiếu lịch sử mạch lạc theo giọng *Illustrated Curiosity* (`9`–`15` từ là nhịp dễ nghe nhất trên tài liệu kỹ thuật, xen kẽ câu ngắn `5–8` từ ở điểm nhấn và tối đa `24` từ — không có bất kỳ câu nào >`25` từ).

---

## 2. Kịch bản Chi tiết từng Cảnh (Scene-by-Scene Script)

<!-- REQUIRED: SCENE_SCRIPT_BLOCKS -->
<!-- RULE: Mọi câu khẳng định dữ kiện phải ghi kèm mã bằng chứng [F-n], nhận định [I-n], giả thuyết [H-n] hoặc giai thoại [U-n]. -->
<!-- RULE: CẤM TUYỆT ĐỐI BỊA ĐẶT TÂM LÝ [RED-03] (Không tự suy diễn nội tâm hoặc bịa thoại khi không có nhật ký/hồi ký gốc). -->

### Phân đoạn 0 (`SEQ-00`): Opening — The Collection (`0:00 - 0:20`)

#### Beat `B01` (`0:00 - 0:20` · `20s`: `non_vo=3s`, `VO avail=17s`) — Visual Contrast Entry
- **Tín hiệu hình ảnh (Visual Cue):** `[HOOK-CONTRAST]` Khung bảng *Field Guide* chia `4` mảng sạch trong editorial montage (`VA-25` M14 `noBG`, `VA-27` AK-47 `noBG`, `VA-39` UH-1, `VA-40` B-52D), ghi rõ không chung tỷ lệ thật; giữ `3 s` im lặng để mắt người xem tự bắt tương phản trước khi narrator vào lời.
- **Tín hiệu âm thanh / Khoảng lặng (`non_vo`):** `0:00–0:03` (`3.0 s`) im lời cho mắt bắt tương phản; motif nhạc khám phá nhẹ bước vào cùng tiếng lật giấy hồ sơ khô gọn trước khi narrator vào lời ở `0:03`.
- **Lời dẫn (Narration):**
  > Side by side, these objects barely look like they belong to the same war `[I-01]`. Some started in the nineteen forties `[F-05, F-13]`. Others were built for nuclear deterrence `[F-15]`. Together, they tell the story of how the Vietnam War changed `[I-01]`.

---

### Phân đoạn 1 (`SEQ-01`): Cluster 1 — The Infantry Arsenal (`0:20 - 2:35`)

#### Beat `B02` (`0:20 - 0:55` · `35s`: `VO avail=35s`) — `M14` vs `AR-15` & `ARPA 1962`
- **Tín hiệu hình ảnh (Visual Cue):** `[ORIENTATION]` `VA-25` (`M14` hai mặt nền sạch `Armémuseum`, `source-tag` góc trên trái) nối vào ảnh tủ kính `VA-26` đặt `M14` thân gỗ cạnh `M16A1`/`AR-15` ngắn gọn, sau đó sang ảnh tư liệu `VA-01` (`NARA 1962`) kèm thẻ năm `1959–1962`.
- **Tín hiệu âm thanh (Audio Cue):** Nhịp nhạc khám phá vừa, êm dưới giọng.
- **Lời dẫn (Narration):**
  > Start in the early nineteen sixties, with two American rifles sharing one display case `[F-01, F-03]`. The M-fourteen—heavy walnut stock, seven-point-six-two millimeter rounds—still looked rooted in World War Two `[F-02, F-03]`. Right beside it sits a shorter black-and-alloy rifle `[F-01]`. In nineteen sixty-two, Pentagon researchers tested the early A-R-fifteen in Vietnam `[F-01]`. Congressional records note they partly wanted a lighter rifle for South Vietnamese soldiers `[F-01]`. In that report, their average build stood at five feet and ninety pounds `[F-01]`.

#### Beat `B03` (`0:55 - 1:35` · `40s`: `VO avail=40s`) — `Ichord Report 1967`, `M16A1` & `M14` Sniper
- **Tín hiệu hình ảnh (Visual Cue):** `[PROOF]` Ảnh lính mang `XM16E1` năm `1966` (`VA-02` `USAHEC`) chuyển sang ảnh lính VNCH năm `1970` (`VA-03` `NARA` hoặc `VA-45` `T8` nhãn `"Technical reconstruction"` nếu có), điểm nổi thanh trích từ điều trần Quốc hội tháng `10/1967` (`BP-03` trong suốt) và con số `21 / 30`.
- **Tín hiệu âm thanh (Audio Cue):** Tiếng gõ máy chữ hồ sơ cực nhỏ chuyển nhịp nghiêm túc hơn khi vào biên bản `1967`.
- **Lời dẫn (Narration):**
  > On paper, its smaller five-point-five-six millimeter round weighed roughly half as much, letting patrols carry more ammunition `[F-02, F-03]`. Yet training manuals don't decide what happens in mud `[F-02, F-04]`. In October nineteen sixty-seven, a Congressional inquiry investigated widespread rifle jams `[F-04]`. Inspectors blamed a nineteen sixty-three ball-powder switch and missing cleaning kits `[F-04]`. Twenty-one of thirty First Cavalry soldiers interviewed reported jammed casings `[F-04]`. Chrome-lined chambers fixed most failures on the M-sixteen-A-one, while tuned M-fourteens stayed on as sniper rifles `[F-03, F-04]`.

#### Beat `B04` (`1:35 - 2:05` · `30s`: `VO avail=30s`) — Counter-Evidence: `SKS` Before & Beside `AK-47`
- **Tín hiệu hình ảnh (Visual Cue):** `[PROOF]` Ảnh studio nền đen `VA-28` (`SKS` `Rama`, hộp đạn chìm và lưỡi lê gập) chuyển tiếp mượt sang ảnh chiến trường `VA-04` (`NARA 1968`, chiến sĩ Củ Chi giữ `SKS` — `dateline` `"1968 · near Saigon"`).
- **Tín hiệu âm thanh (Audio Cue):** Đổi sắc thái ấm hơn, gọn gàng.
- **Lời dẫn (Narration):**
  > Across the lines, popular memory pictures every Vietnamese fighter carrying an A-K-forty-seven `[I-01, F-06]`. Archival photos from the sixties tell a wider story `[F-06]`. Right beside the Kalashnikov came a semi-automatic carbine holding ten rounds internally, with a folding bayonet beneath its barrel `[F-06]`. Known as the S-K-S, or Type Fifty-six carbine, it armed local guerrillas and regular battalions alike `[F-06]`.

#### Beat `B05` (`2:05 - 2:35` · `30s`: `VO avail=30s`) — `AK-47` vs `SKS`: Shared `7.62x39mm` & `[G-1]`
- **Tín hiệu hình ảnh (Visual Cue):** `[SCALE]` Đặt `VA-27` (`AK-47 Type 2 noBG`) song song `VA-28` (`SKS`) kèm thẻ chứng cứ `VA-05` (`USAHEC` ảnh thực địa); hiển thị dải chú thích `7.62×39mm Shared Cartridge` theo mẫu `BP-02`.
- **Tín hiệu âm thanh (Audio Cue):** Nhịp đều, giữ không gian sạch dưới chữ so sánh.
- **Lời dẫn (Narration):**
  > Set it beside the curved-magazine A-K-forty-seven—Soviet models and Chinese copies—and one supply rule stands out `[F-06]`. Intelligence guides list the standard A-K at four-point-three kilograms with thirty rounds `[F-06]`. Open files don't record year-by-year ratios between those two rifles `[G-1]`. What they prove is logistics: both fired the exact same seven-point-six-two by thirty-nine millimeter round `[F-06]`.

---

### Phân đoạn 2 (`SEQ-02`): Cluster 2 — Beyond the Rifle (`2:35 - 4:35`)

#### Beat `B06` (`2:35 - 3:10` · `35s`: `VO avail=35s`) — `40mm M79` Visual Oddity
- **Tín hiệu hình ảnh (Visual Cue):** `[HOOK-CONTRAST]` Ảnh màu `VA-29` (`40mm M79` nền sạch `PD`) mở khung cận vào phần bản lề gập nòng tổng thể (phi thao tác), nối sang ảnh người lính mang `M79` thực địa `VA-11` (`USAHEC`).
- **Tín hiệu âm thanh (Audio Cue):** Điểm nhấn vui nhẹ trong motif nhạc khám phá khi dáng súng giống súng săn xuất hiện.
- **Lời dẫn (Narration):**
  > Between a hand grenade and a mortar sat an awkward distance `[F-07]`. America's answer looked, honestly, like an oversized single-barrel hunting shotgun `[F-07]`. Designed from nineteen fifty-two, the forty-millimeter M-seventy-nine hinged open to launch one explosive round far beyond throwing range `[F-07]`. Issued widely from nineteen sixty-one, it looks quaint on a museum wall—yet Vietnam made it standard squad gear for the first time `[F-07]`.

#### Beat `B07` (`3:10 - 3:45` · `35s`: `VO avail=35s`) — `M60` & `RPD` Logistics Web
- **Tín hiệu hình ảnh (Visual Cue):** `[ORIENTATION]` Ảnh tủ trung liên bảo tàng `VA-38` (`CC0`, `M60` giá giữa) nối nhanh qua ảnh `VA-09` (`NARA` lính Mỹ giữ `M60`), rồi đối xứng sang ảnh màu `VA-36` (`RPD` hộp trống `100` viên) và `VA-10` (`NARA 1968`).
- **Tín hiệu âm thanh (Audio Cue):** Nhịp gõ nhẹ giữ cảm giác liên kết mạng lưới tiếp tế.
- **Lời dẫn (Narration):**
  > Sustained squad fire pulled both sides toward belt-fed machine guns `[F-08]`. Allied troops relied on one multi-role seven-point-six-two millimeter gun—the M-sixty—mounted on bipods, helicopter doors, and armored carriers `[F-08]`. Facing them, squads carried the Soviet-designed R-P-D light machine gun with a hundred-round belt drum `[F-08]`. Crucially, that drum carried the same cartridge as the S-K-S and A-K `[F-08]`.

#### Beat `B08` (`3:45 - 4:15` · `30s`: `VO avail=30s`) — Field Mix & `[RE-HOOK]`
- **Tín hiệu hình ảnh (Visual Cue):** `[PROOF]` Ảnh `VA-15` (`NARA 1966` kho vũ khí thu giữ đa chủng loại) mở `pan-and-tilt-reveal` chậm qua nhiều thế hệ súng khác nhau xếp cạnh nhau.
- **Tín hiệu âm thanh (Audio Cue):** Nhạc rút gọn dần về nhạc nền tối giản hơn để chuẩn bị hạ tông sang `B09`.
- **Lời dẫn (Narration):**
  > Examine a nineteen sixty-six photograph of captured field gear, and neat national charts dissolve fast `[I-01]`. Fighters carried Soviet patterns built in Chinese factories, World War Two holdovers, and captured American rifles together `[I-01]`. Clean uniformity rarely survived the jungle—helping spark one of the war's oddest hybrids `[I-01, F-05]`.

#### Beat `B09` (`4:15 - 4:35` · `20s`: `VO avail=20s`) — Sober Grounding: Mines & Booby Traps (`Claymore` & `CMH`)
- **Tín hiệu hình ảnh (Visual Cue):** `[PROOF]` Ảnh bảo tàng `VA-30` (`M18A1 Claymore`, thấy rõ mặt vỏ dập chữ `"FRONT TOWARD ENEMY"`) nối sang ảnh cảnh giác hiện trường `VA-13` (`Long Bình 1970`, giữ nguyên khung ngoài, **tuyệt đối không** phóng to kíp hay dây).
- **Tín hiệu âm thanh (Audio Cue):** Hạ nhạc xuống tối thiểu, giữ room tone trầm ổn định; hoàn toàn tôn trọng, không hiệu ứng nổ.
- **Lời dẫn (Narration):**
  > One weapon class never fit a rifle rack `[F-11]`. Curved olive Claymore mines, stamped 'Front Toward Enemy,' guarded night perimeters `[F-11]`. Meanwhile, an Army study estimated Viet Cong mines and traps caused around seventy percent of surveyed vehicle losses and twenty percent of casualties `[F-11]`.

---

### Phân đoạn 3 (`SEQ-03`): Cluster 3 — Weapons of Necessity (`K-50M`, `4:35 - 6:15`)

#### Beat `B10` (`4:35 - 5:05` · `30s`: `non_vo=2s`, `VO avail=28s`) — Visual Comparison & Question
- **Tín hiệu hình ảnh (Visual Cue):** `[HOOK-CONTRAST]` Đặt cạnh nhau trong montage đối sánh sạch: trên là `VA-08` (`PPSh-41` 4K `CC0`), dưới là `VA-07` (`K-50M` bảo tàng trong khung `contain`, hoặc `VA-44` `T8` `"Technical reconstruction"`). Dành `2 s` im lặng để mắt người xem tự phát hiện phần đầu nòng cắt ngắn và báng rút.
- **Tín hiệu âm thanh / Khoảng lặng (`non_vo`):** `4:35–4:37` (`2.0 s`) lặng để mắt tự bắt hình; chuyển sang chủ đề nhạc chậm, tinh tế kiểu micro-story bảo tàng.
- **Lời dẫn (Narration):**
  > Pause on these two outlines `[F-05]`. Above hangs a full-length Soviet submachine gun from World War Two, wooden stock intact `[F-05]`. Below sits a lighter nineteen sixty-two Vietnamese firearm clearly sharing the same barrel shroud `[F-05]`. How did one jungle submachine gun gather design DNA from three different countries `[F-05]`?

#### Beat `B11` (`5:05 - 5:45` · `40s`: `VO avail=40s`) — Provenance Micro-Story (`USSR -> PRC -> Z1 / MAT-49`)
- **Tín hiệu hình ảnh (Visual Cue):** `[ORIENTATION]` Bản đồ dòng chảy tối giản `CH-12` (`<= 3` vùng chính, có chuyển động định hướng) kèm thẻ mốc năm `1941 -> 1950 -> 1962` (`T4`), chuyển về `VA-08` (`PPSh-41` trống `71` viên) và phác họa ngoại hình gọn `K-50M` (`0` thao tác gia công).
- **Tín hiệu âm thanh (Audio Cue):** Tiếng bút chì/giấy lưu trữ nhẹ theo các mốc năm `1941`, `1950`, `1962`.
- **Lời dẫn (Narration):**
  > The trail crosses three nations and one small workshop `[F-05]`. Soviet factories first built the P-P-Sh-forty-one around a heavy seventy-one-round drum `[F-05]`. China later built its own copy, the Type Fifty, which reached Vietnam `[F-05]`. In nineteen sixty-two, North Vietnam's Z-One workshop trimmed about seventy-six millimeters off the barrel shroud `[F-05]`. Engineers chose a thirty-five-round curved magazine and borrowed a sliding wire stock from France's M-A-T-forty-nine `[F-05]`.

#### Beat `B12` (`5:45 - 6:15` · `30s`: `VO avail=30s`) — `DIA` Archival Record & `[G-3]` Uncertainty
- **Tín hiệu hình ảnh (Visual Cue):** `[PROOF]` Khung trang tổng quan `VA-41` (`DIA DST-1110H-394-76, p. 81`, **tuyệt đối không zoom controls**) với nhãn nguồn rõ góc trên trái, sau đó lùi rộng nối sang mặt trận cơ giới ở `B13`.
- **Tín hiệu âm thanh (Audio Cue):** Tiếng mở trang hồ sơ lưu trữ, nhạc nhấc nhẹ chuẩn bị chuyển quy mô lớn.
- **Lời dẫn (Narration):**
  > That hybrid origin isn't postwar folklore `[F-05]`. Page eighty-one of the American Defense Intelligence Agency's recognition guide records the K-Fifty-M alongside its foreign ancestors `[F-05]`. Open records still leave workshop production totals unconfirmed `[G-3]`. Yet as one surviving object, it captures an army adapting imported hardware just before armored columns arrived `[F-05, I-01]`.

---

### Phân đoạn 4 (`SEQ-04`): Cluster 4 — Armor & Anti-Armor (`6:15 - 7:55`)

#### Beat `B13` (`6:15 - 6:50` · `35s`: `VO avail=35s`) — Steel Comes Ashore (`M48A3`, `ACAV`, `PT-76`, `T-54`)
- **Tín hiệu hình ảnh (Visual Cue):** `[SCALE]` Chuyển từ súng bảo tàng ra ảnh chiến trường mở rộng: `VA-16` (`M48A3` đã cắt viền trắng, `dateline` `"1965–1967 · Central Coast"`), `VA-17` (`M113 ACAV` 1970 thấy rõ tấm khiên nóc xe), và ảnh màu `VA-18` (`T-54` bảo tàng Hà Nội).
- **Tín hiệu âm thanh (Audio Cue):** Mở rộng phối khí dây trầm tạo cảm giác nặng của vỏ thép (không làm nhạc hùng tráng ca ngợi hỏa lực).
- **Lời dẫn (Narration):**
  > By the mid-nineteen sixties, foot soldiers shared roads with steel `[F-12]`. American Marines landed M-forty-eight-A-three medium tanks along the central coast in March nineteen sixty-five `[F-12]`. A year later, Army units bolted gun shields onto open M-one-thirteen carriers—copied directly from South Vietnamese crews in nineteen sixty-three `[F-12]`. From nineteen sixty-eight onward, North Vietnamese columns committed amphibious P-T-seventy-six and T-fifty-four tanks `[F-12]`.

#### Beat `B14` (`6:50 - 7:25` · `35s`: `VO avail=35s`) — Hanoi Wall Counterparts: `B40` (`RPG-2`) vs `B41` (`RPG-7`)
- **Tín hiệu hình ảnh (Visual Cue):** `[PROOF]` Ảnh màu tường Bảo tàng Hà Nội `VA-32` (`B40` ở trên, `B41` loa đuôi ở dưới, ghi công `kitmasterbloke CC BY 2.0`), chuyển sang ảnh chiến trường `VA-14` (`USAHEC`) kèm `dateline` `"1972 · Northern Border (Quang Tri)"`.
- **Tín hiệu âm thanh (Audio Cue):** Giữ nhịp chắc, rõ ràng khi chuyển giữa hai mẫu ống phóng trên vách bảo tàng.
- **Lời dẫn (Narration):**
  > Heavy armor pushed shoulder-fired anti-tank rocket launchers onto every front `[F-09]`. On one Hanoi museum wall, that shift sits inches apart `[F-09]`. Above hangs the straight-tubed B-forty—the Soviet R-P-G-two issued from nineteen sixty-five `[F-09]`. Below sits its flared-tail successor, the B-forty-one or R-P-G-seven—photographed with soldier Le Van Ninh near the northern border in nineteen seventy-two `[F-09]`.

#### Beat `B15` (`7:25 - 7:55` · `30s`: `VO avail=30s`) — `M72 LAW` & Bridge to Artillery
- **Tín hiệu hình ảnh (Visual Cue):** `[ORIENTATION]` Ảnh màu `VA-31` (`M72 LAW noBG` **giữ cỡ tổng quan trên trang Field Guide, cấm zoom vào tem chữ Phần Lan**) cùng ảnh `VA-12` (`NARA 1968`) và bản đồ nhỏ `CH-12` đánh dấu *Central Highlands (Kontum, May 1972)*.
- **Tín hiệu âm thanh (Audio Cue):** Nhạc chuyển tông rộng hơn dẫn sang cụm pháo binh.
- **Lời dẫn (Narration):**
  > Facing those tanks, American and South Vietnamese squads carried a disposable sixty-six-millimeter telescoping tube called the M-seventy-two Law `[F-10]`. In May nineteen seventy-two across the Central Highlands, South Vietnam's Twenty-Third Division trained crews to meet advancing armor `[F-10]`. Yet shoulder launchers reached only hundreds of meters—while heavier duels raged miles behind them `[F-10, F-13]`.

---

### Phân đoạn 5 (`SEQ-05`): Cluster 5 — The Heavy Arsenal (`7:55 - 9:45`)

#### Beat `B16` (`7:55 - 8:30` · `35s`: `VO avail=35s`) — Airmobile `105mm` (`M101A1` -> `M102`)
- **Tín hiệu hình ảnh (Visual Cue):** `[SCALE]` Đồ họa *Field Guide* `T4` cho thấy góc xoay `360°` (`6,400 mils`) phi thao tác của pháo `105mm M102` cạnh ảnh `105mm` sạch `NARA 111-CCV-635-CC56035` (`PD-USGov`, hoặc `VA-39`/`CH-47` bối cảnh không vận). *(Đã loại `VA-22` & `VA-34` theo `assets/MANIFEST.md`).*
- **Tín hiệu âm thanh (Audio Cue):** Nhịp trống trầm nhẹ tạo độ nặng vật lý không gian mở.
- **Lời dẫn (Narration):**
  > Until now, almost every weapon here rode on a soldier's shoulder `[I-01]`. Artillery turned the war into industrial logistics `[F-13]`. Early batteries towed World War Two howitzers before shifting in March nineteen sixty-six to the lighter M-one-oh-two `[F-13]`. Shedding weight let helicopters sling-load it onto hilltops, where its carriage spun three hundred sixty degrees `[F-13]`.

#### Beat `B17` (`8:30 - 9:10` · `40s`: `non_vo=2s`, `VO avail=38s`) — Industrial Limits (`175mm M107` Bien Hoa `1969`)
- **Tín hiệu hình ảnh (Visual Cue):** `[PROOF]` Giữ `2 s` trên bức ảnh tư liệu `VA-23` (`NARA 1969`, `dateline` `"1969 · Bien Hoa, north of Saigon"`): người lính đứng bên nòng pháo `175mm M107` tháo rời trên bệ gỗ (ở mức lao động/hậu cần, không hướng dẫn bảo trì; hoặc tùy chọn `VA-46` `T8` `"Technical reconstruction"`).
- **Tín hiệu âm thanh / Khoảng lặng (`non_vo`):** `8:30–8:32` (`2.0 s`) giữ tiếng không gian tĩnh có kiểm soát khi `VA-23` lên hình trước khi narrator vào lời.
- **Lời dẫn (Narration):**
  > At heavier calibers, industrial limits looked like pure physical labor `[F-13]`. Outside Saigon in nineteen sixty-nine, crews stood beside the massive detached tube of an M-one-oh-seven one-seventy-five-millimeter self-propelled gun `[F-13]`. Its one-hundred-seventy-four-pound shells flew past thirty kilometers `[F-13]`. Intense pressure wore tubes out after roughly three hundred maximum-charge shots, forcing engineers to cut barrel swaps from six hours down to two `[F-13]`.

#### Beat `B18` (`9:10 - 9:45` · `35s`: `VO avail=35s`) — `130mm M-46` & Reach to the Runway
- **Tín hiệu hình ảnh (Visual Cue):** `[SCALE]` Ảnh màu `VA-24` (`130mm M-46`, Bảo tàng LSQS Hà Nội, `CC BY 2.0`), sau đó chuyển qua bản đồ `CH-12` đơn giản nối hai điểm kiểm chứng: *DMZ / Khe Sanh (1968)* và *Bien Hoa north of Saigon (April 1975)*.
- **Tín hiệu âm thanh (Audio Cue):** Chuyển mượt motif nhạc hướng lên không gian rộng cho cụm Bầu trời.
- **Lời dẫn (Narration):**
  > Answering across the artillery zone was North Vietnam's long-barreled one-thirty-millimeter M-forty-six towed gun `[F-14]`. Reaching well beyond twenty kilometers, it shelled positions near the northern demilitarized zone from nineteen sixty-eight onward `[F-14, U-01/G-4]`. In April nineteen seventy-five, Vietnamese records report eighty-nine shells struck an airbase north of Saigon `[F-14]`. Runways closed and over twenty aircraft burned—where artillery touched the sky `[F-14, F-15]`.

---

### Phân đoạn 6 (`SEQ-06`): Cluster 6 — War in the Sky (`9:45 - 11:30`)

#### Beat `B19` (`9:45 - 10:15` · `30s`: `VO avail=30s`) — Helicopters Brief Intro (`H-21`, `UH-1`, `AH-1G`)
- **Tín hiệu hình ảnh (Visual Cue):** `[ORIENTATION]` Ảnh màu `VA-39` (`UH-1 Iroquois` bảo tàng VASC `CC0`, cửa trượt mở) nối sang ảnh `VA-19` (`USAF 1970` bàn giao VNAF) với mốc `Dec 1961 -> Sept 1967`.
- **Tín hiệu âm thanh (Audio Cue):** Âm tầng không gian mở, không tiếng cánh quạt giả gây ồn lời đọc.
- **Lời dẫn (Narration):**
  > No machine defined daily Vietnam photography quite like the helicopter `[F-15]`. Thirty-two American H-twenty-one transports reached Saigon in December nineteen sixty-one, before the open-door Huey became the main troop carrier `[F-15]`. Dedicated Cobra gunships followed in September nineteen sixty-seven `[F-15]`. Yet rotorcraft worked just above the treetops, far below Cold War aircraft flying miles overhead `[F-15]`.

#### Beat `B20` (`10:15 - 10:55` · `40s`: `VO avail=40s`) — `B-52D Big Belly` vs `S-75 / SAM-2`
- **Tín hiệu hình ảnh (Visual Cue):** `[HOOK-CONTRAST]` Ảnh màu `VA-40` (`B-52D` #56-0689 tại Duxford `CC BY-SA 2.0`, phóng cận nhẹ vào sơn bụng đen & hàng bóng bom mũi máy bay) nối qua ảnh không kích `VA-20` (`USAF 1967`), rồi đối xứng sang ảnh màu `VA-21` (`SAM-2` Bảo tàng PKKQ Hà Nội `CC BY 2.0`).
- **Tín hiệu âm thanh (Audio Cue):** Đẩy đầy lớp nhạc dây kết thúc chu kỳ tăng tầng quy mô.
- **Lời dẫn (Narration):**
  > That dark underside at the Duxford museum marks a dramatic conversion `[F-15]`. Built for nuclear deterrence, B-fifty-two bombers were reconfigured for conventional bombs in nineteen sixty-five `[F-15]`. Modified Big Belly planes carried up to one hundred eight bombs, logging over one hundred twenty-six thousand sorties `[F-15]`. Rising to meet them was North Vietnam's S-seventy-five missile—or SAM-two—which scored its first downing in July nineteen sixty-five `[F-15]`.

#### Beat `B21` (`10:55 - 11:30` · `35s`: `non_vo=2s`, `VO avail=33s`) — Dual-Record Honesty (`December 1972` `H-01`)
- **Tín hiệu hình ảnh (Visual Cue):** `[PROOF]` Đồ họa *Editorial Borderless* (`BP-03` trong suốt) đặt trên nền `VA-20`/`VA-21` chuyển động chậm, tách `3` cột nguồn minh bạch: `USAF History (11 days): 15 B-52s` vs `Nhan Dan (2011): 27 B-52s` vs `VN National Museum of History (2012): 29/34`. Giữ `2 s` lặng đầu để người xem đọc nhãn nguồn trước lời giải thích.
- **Tín hiệu âm thanh / Khoảng lặng (`non_vo`):** `10:55–10:57` (`2.0 s`) lặng cho người xem nhìn `3` cột số liệu khác nhau; hạ nhạc dây xuống tông điềm tĩnh, rành mạch.
- **Lời dẫn (Narration):**
  > In December nineteen seventy-two, both systems clashed over northern skies—leaving sharply different counts `[F-15, H-01]`. Air Force records list fifteen B-fifty-twos lost across eleven days of Linebacker Two `[F-15]`. Vietnamese press reports cite twenty-seven, while Hanoi's National Museum of History cites twenty-nine of thirty-four aircraft total `[F-15]`. Historians point to different counting windows and damage rules `[H-01]`.

---

### Phân đoạn 7 (`SEQ-07`): Collection Payoff, Sources & End Screen (`11:30 - 12:15`)

#### Beat `B22` (`11:30 - 11:55` · `25s`: `VO avail=25s`) — Collection Reveal & Grounded Payoff
- **Tín hiệu hình ảnh (Visual Cue):** `[SCALE]` *Collection Reveal* (`T4`) gom lại các nhóm sạch bản quyền (`M14, AK-47, M79, K-50M, B40/B41, M107/M-46, UH-1, B-52D, SAM-2`) cùng mốc `1955–1975` xác minh (không gamify hay xếp hạng thắng/bại).
- **Tín hiệu âm thanh (Audio Cue):** Quay lại motif nhạc mở đầu, khép câu nhạc trọn vẹn ở `11:55`.
- **Lời dẫn (Narration):**
  > Put this entire gallery side by side, and one truth stays clear `[I-01]`. These weapons didn't arrive from a single decade, and they didn't move in only one direction `[I-01]`. From adapted nineteen forties submachine guns to high-altitude missiles, every object records how armies pushed old designs and new hardware to fit one war `[I-01]`.

#### Beat `B23` (`11:55 - 12:15` · `20s`: `VO=N/A`) — `Selected Sources` & End Screen (`CH-9`, `03_STYLE_GUIDE.md §1.3`)
- **Tín hiệu hình ảnh (Visual Cue):** `[BREATH]` Thẻ `Selected Sources` (`BP-04`, sạch 100% mã nội bộ: `U.S. Army Center of Military History (CMH Pubs 90-4, 90-12, 90-17-1, 90-21-1) · U.S. House Ichord Report (Oct. 1967) · DIA DST-1110H-394-76 (1983) · Strategic Air Command Study No. 105 · Vietnam Military History Museum, National Museum of History & Nhan Dan Archives`) + dẫn link `Episode Research Notes` dưới mô tả (`11:55–12:05`), chuyển sang màn kết kênh *WHERE THEY STOOD* vùng trái (`12:05–12:15`, giữ vùng phải sạch cho nút Subscribe / End Screen chuẩn `03_STYLE_GUIDE.md §1.3`).
- **Tín hiệu âm thanh (Audio Cue):** Nhạc kết tách riêng sạch sẽ, nhỏ dần về room tone `-36 dB`.
- **Lời dẫn (Narration):** Không có lời. *(Theo Blueprint đã duyệt tại `HG-1` và `04_STORY_ARCHITECTURE.md` `B23`, `CTA` giữ thuần chữ trên màn hình kết mà không hứa hẹn tập chưa công khai.)*

---

**Bàn giao phần kết và nguồn (`QG-5 -> QG-6`):**
- **CTA:** Không có lời thoại CTA; dùng chữ chuẩn kênh bên trái ở `12:05–12:15` (`WHERE THEY STOOD · The Vietnam War, told from where they stood · Subscribe for more stories`), chừa vùng phải sạch cho nút Subscribe.
- **Selected Sources & Research Notes:** Đặt thẻ nguồn công khai tại `11:55–12:05` (sạch `100%` mã nội bộ `SRC/VA/F/B`), kèm danh sách ghi công bắt buộc của các tệp `CC BY` & `CC BY-SA` trong mô tả / `Episode-Research-Notes.md`.

## 2b. Kiểm toán Giả định Khán giả & Độ chuẩn Chứng cứ (`AA-01`..`AA-24`, [GUIDE_VOICEOVER_WRITING §2b](../../../../../../Documentary-System/common/guides/GUIDE_VOICEOVER_WRITING.md))

| Mã `AA-nn` | Vị trí (`Beat / Câu`) | Phát hiện giả định (Kịch bản đang mặc định gì?) | Mức độ (`High` / `Medium` / `Low`) | Đề xuất & Trạng thái xử lý |
| :---: | :---: | :--- | :---: | :--- |
| `AA-02` | `B04`, `B11`, `B14`, `B20` | Các mã ký hiệu súng/tên lửa (`SKS`, `PPSh-41`, `MAT-49`, `B40/RPG-2`, `S-75/SAM-2`) dễ làm người xem phổ thông vấp nếu đọc trước vai trò. | `Medium` | Đã áp dụng `Function-First` ở mọi chỗ: giới thiệu *"semi-automatic carbine"*, *"Soviet submachine gun"*, *"shoulder-fired anti-tank rocket launchers"*, *"surface-to-air missile"* trước tên gọi. |
| `AA-03` | `B13..B18` | Nếu đọc dồn 6 tên tỉnh/căn cứ Việt Nam (*Da Nang, Lang Vei, Quang Tri, Kontum, Bien Hoa, Khe Sanh*), khán giả quốc tế mất định vị bản đồ. | `High` | Đã gom về `3` vùng trực quan (`central coast`, `northern border / DMZ`, `Central Highlands`, cùng điểm neo `near Saigon`), đẩy tên địa bàn cụ thể (`Bien Hoa`, `Quang Tri`, `Kontum`) lên `dateline`/map Tầng 6. |
| `AA-07` | `B01, B10, B14, B21` | Kịch bản dựa vào nhận diện hình ảnh trực tiếp (*"Pause on these two outlines"*, *"sits inches apart"*, bảng số `12/1972`). | `Medium` | Đã ghi rõ chỉ dẫn hình trong `Visual Cue` (`VA-08 vs VA-07`, `VA-32`, `BP-03` `3` cột nguồn) — bàn giao Tầng 6–7 kiểm khung thực tế. |
| `AA-08` | `B17`, `B18` | Số liệu `174-pound`, `300 rounds`, `89 shells` và phạm vi `[G-4]` dễ bị hiểu sai nếu thiếu neo. | `Medium` | Neo `300` phát vào *"wearing out tubes"* & *"cutting barrel swaps from 6 hours to 2"*; giữ `130mm` ở mức an toàn *"well beyond twenty kilometers"* tránh cứng `27.4 km` chưa xác minh sơ cấp. |
| `AA-11` | `B04`, `B21` | Khán giả mới dễ mặc định toàn bộ phía VN chỉ có `AK-47` hoặc chốt chỉ có `1` con số `B-52` thiệt hại đúng tuyệt đối. | `High` | Đưa `SKS` làm phản chứng ngay `B04`; tách rõ `3` chủ thể công bố (`USAF 15`, *Nhan Dan* `27`, *National Museum of History* `29/34`) kèm `[H-01]` tại `B21`. |
| `AA-18` | `B09`, `B03` | Có nguy cơ nhầm tỷ lệ mẫu khảo sát (`21/30` lính `1st Cav`, `70%` thiệt hại xe / `20%` thương vong) thành thống kê toàn cuộc chiến. | `Medium` | Đã khóa đúng chủ thể mẫu (*"Twenty-one of thirty First Cavalry soldiers interviewed"*, *"a U.S. Army study estimated... of surveyed vehicle losses"*). |
| `AA-22` / `AA-23` | `B01..B22` | Phải đối chiếu 1:1 sau khi chuẩn hóa toàn bộ chữ số & ký hiệu trong `05b` và khớp cửa sổ từng beat ở `148 WPM`. | `High` | **Đã xử lý & xác chứng:** khớp `22/22` beat (`0` mismatch giữa `05`, `05b §4` & `05b §3b T01..T89`), mọi beat vừa trọn `VO avail` (`1,371` từ = `555.8 s` / `706 s`). |
| `AA-24` | `B23` (`11:55–12:15`) | Màn `Selected Sources` và `End Screen` `20s` phải chừa vùng phải sạch và giữ `>= 10–15 s` không chữ chồng nút. | `Medium` | Đã khóa `VO=N/A` `20s` cuối (`10s` `Selected Sources` + `10s` End Screen vùng trái) bàn giao Tầng 6–7. |

## 3. Rà soát Tiêu chuẩn Cổng QG-5 (Evaluation Matrix)

- [x] `[QG5-CRIT-1]` (`[RULE-05-PASS-LOG]`): Nhật ký đủ 3 lượt `Pass A` (`1,620`), `Pass B` (`1,442`), `Pass C` (`1,371` từ đọc / `1,207` từ ghép) với ngày lập `2026-12-12` và biên bản chỉnh sửa rõ ràng.
- [x] `[QG5-CRIT-2]` (`AA-23`): `555.8 s` VO @ `148 WPM` (`basis=effective`) + `29.0 s` `non_vo` = `584.8 s` nằm trọn trong từng cửa sổ `B01..B23` (`735 s` / `12:15`); âm thanh thật ghi rõ `chưa đo / chờ Owner TTS tại Tầng 8`.
- [x] `[QG5-CRIT-3]` (`[RULE-05-TAGGING]`, `[RULE-05-LEVEL-FREEZING]`): `100%` khẳng định dữ kiện gắn `[F-01..15]`, `[I-01]`, `[H-01]`, `[G-1/3/4]`; tách rõ `15` (USAF), `27` (*Nhân Dân*), `29/34` (*BTLSQG*) và không ghép sự kiện giả.
- [x] `[QG5-CRIT-4]` (`[RULE-05-NO-FABRICATION]`, `[BAN-06]`): `0` bịa đặt tâm lý (`[RED-03]`) và `0` chi tiết tháo lắp, bảo trì, kích nổ hay bảng hiệu năng sát thương vũ khí.
- [x] `[QG5-CRIT-5]` (`[RULE-05-PRONUNCIATION]`): Đủ bảng phát âm + `/IPA/` trong [`05b_VOICE_PRODUCTION.md`](05b_VOICE_PRODUCTION.md) §2 (`Le Van Ninh`, `P-P-Sh-forty-one`, `SAM-two`, `M-one-oh-seven`, `Duxford`...), giữ nguyên văn sạch không chèn tag điều khiển chưa kiểm chứng; kiểm nghe thật giao Tầng 8.
- [x] `[QG5-CRIT-6]`: Cửa mở `B01` (`3s` hold + `15.0s` lời) đi thẳng vào tương phản `4` hiện vật đáp ứng ngay `Title A` + `Thumbnail Concept A`.
- [x] `[QG5-CRIT-7]` (`[RULE-05-AI-DELIVERY]`): Đối chiếu Python cho thấy `0` mismatch giữa `05`, `05b §4` và `T01..T89` (`D-212`); `strip_voice_tags.py --markdown --check --allow=""` trả về `removed 0 tag(s)`, exit `0`.
- [x] `[QG5-CRIT-8]`: Đã bàn giao `Selected Sources` sạch mã nội bộ (`B23`), liệt kê nghĩa vụ ghi công `CC BY/SA`, `Episode Research Notes` và màn hình kết vùng trái không thoại.
- [x] `[QG5-CRIT-9]` (`[RULE-05-ORAL-SYNTAX]`): `check_narration.py --lang en` (`89` câu): `10/11` tiêu chí `PASS` (`0` câu >25w, `0` multi-date, `0` lặp opener); `NR-11` đã đánh giá phù hợp giọng đối sánh kỹ thuật.
- [x] `[QG5-CRIT-10]` (`[RULE-05-AUDIENCE-ASSUMPTION-AUDIT]`): Hoàn tất bảng `AA-01..24` ở `§2b` (`Toponym Budget <= 3` vùng, `Function-First`, `Subgroup scope`, `AA-22/23` xác nhận, bàn giao `AA-07` & `AA-24` cho Tầng 6–7).
