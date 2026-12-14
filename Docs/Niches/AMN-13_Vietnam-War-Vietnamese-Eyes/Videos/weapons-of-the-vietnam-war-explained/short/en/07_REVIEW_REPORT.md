# 07 — Báo cáo Phản biện Độc lập 5 Vai (Five-Role Review Report — Bản ngắn 9:16)

<!-- SCHEMA: REVIEW_REPORT_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS, HG2_APPROVAL -->
- **Video:** The Weapons of the Vietnam War Explained — Funnel Short (`weapons-of-the-vietnam-war-explained`)
- **Định dạng:** Bản ngắn 9:16 <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Phản biện (`ACTIVE_REVIEW_PROFILE`):** `Profile A: Short 9:16` (`1080×1920 @ 30 fps`, thực đo tiền kỳ `63.10 s` · `11` shot · `6` beat · `12/12` câu TTS đo thật `54.00 s`). Đối chiếu [`short/03_DIRECTOR_BLUEPRINT.md`](../03_DIRECTOR_BLUEPRINT.md) (`v1.2`, `HG-1 LOCKED`) và toàn bộ ràng buộc ngách `AMN-13`.
- **Giai đoạn Kiểm định (`RULE-07-IDEA-LEVEL`):** `Idea Stage` (`Pre-Production Complete / Audio Measured / Preview-Pilot Built` — `12/12` tệp thoại `Chuck Miller · Eleven v4` = `54.00 s` và `11/11` khung xem trước `preview/S01..S11_preview.jpg` từ `VP-040_en/timeline.json` đã dựng/đo kiểm thực tế; các hạng mục phụ thuộc bản `.mkv` cuối như loudness mix `-14.0 LUFS`, vị trí phụ đề/`source_line` sau khi tinh chỉnh `pack.json` cho `9:16` và kiểm điện thoại được tách riêng sang **`chờ dựng`** Tầng 8 sau khi Owner phê duyệt 🔴 **`HG-2`**).
- **Tính độc lập ngữ cảnh (`RULE-07-INDEPENDENCE`):** Thực thi qua subagent `research` độc lập (`e7316166-d9f3-48b2-86ac-71eecea604d6` — read-only, không chỉnh sửa tệp) tách khỏi phiên viết kịch bản và dàn storyboard: **Vòng 1 (`🟡 REVISE`)** mở kiểm toàn bộ hồ sơ + `11/11` khung preview + `VP-040_en`; **Vòng 2 (`🟢 PASS (QG-7)`)** phúc kiểm độc lập các sửa đổi đóng `ERR-01..ERR-03` và soi lại `S02`, `S05`, `S11`. *Công khai trung thực:* độc lập về ngữ cảnh hội thoại sạch (*context-independent*), cùng họ mô hình nền tảng.
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes
- **Ngày lập:** 2026-12-14 <!-- FORMAT: YYYY-MM-DD -->
- **Quản lý phiên bản (`Versioning`):** `ARTIFACT_VERSION: 1.0` · `UPSTREAM_VERSIONS: 01 v1.2, 02 v2.1, short/03 v1.2 (HG-1), short/04 v1.1, short/en/05 v1.2, 05b v1.2 (12/12 TTS), 06 v1.0, 06b v1.0, VP-040_en` · `LAST_VALIDATED: 2026-12-14`
- **Cổng chất lượng:** `QG-7` (trước khi trình 🔴 **HUMAN GATE 2**)
- **Kết luận:** 🟢 PASS (QG-7) <!-- ENUM: "🟡 REVISE", "🟢 PASS (QG-7)", "🔴 BLOCKED" -->

---

## 0. Kết quả Sàng lọc Cơ học Trước & Sau Phúc kiểm (Mechanical Screening Summary)

| Công cụ / Hạng mục kiểm cơ học | Kết quả Vòng 1 | Kết quả Vòng 2 (Sau sửa `ERR-01..03`) | Bằng chứng & Giải trình |
| :--- | :---: | :---: | :--- |
| `check_narration.py ...short/en/05_SCRIPT.md --lang en` | `0 FAIL`, `1 REVIEW (NR-2)` *(bảng `05` §1 lệch cũ)* | **`0 FAIL`, `1 REVIEW (NR-2)` — Khớp 100%** | `18 sentences` (gồm `6` dòng heading beat `= 0`). Vector thực tế: `4 10 0 14 14 0 12 10 0 1 5 6 0 12 15 0 12 11`. `NR-2` gắn cờ `sentences 9-10; sentences 10-11` do `"Well..."` (`1w`) + `"that's quite a family tree!"` (`5w`) tại `B04` — hợp nhịp punchline `T07`; đã đồng bộ vào `05_SCRIPT.md` dòng 29–31. |
| `craft_signals.py ... --format short --lang en` | `2/12 JUSTIFIED` | **`2/12 JUSTIFIED`** (`CR-01..07, 10..12`: `none`) | `11 shots`. `CR-08` (`VA-08: S01,02,11`; `VA-07: S01,04,05,06,09,11`; `VA-41: S07,08,09`) và `CR-09` (`first shot lasts 7 s`) đều được giải trình **`JUSTIFIED`**. |
| `check_stock.py ... --format short --lang en` | `exit 0` (`9 codes`) | **`exit 0` (`9 codes, 0 missing`)** | `BGM-23, BGM-24, FX-02, FX-08, SFX-04, SFX-05, SFX-25, SFX-28, SFX-51` đều `in stock`. |
| `strip_voice_tags.py ...05b_VOICE_PRODUCTION.md` | `0` tag lạ | **`0` tag lạ (`removed 0 tag(s)`)** | Khớp allowlist `AMN-13` (`D-218`); khối sạch §4 (`--allow=""`) có `0` tag nhúng; `0` `BANNED_TAGS`. |
| `storyboard_html.py --check-previews` & `VP-040_en` | `11/11` (`ERR-01/02` ở `S05/S11`) | **`11/11 shots rendered, 0 missing files`** | `.\vidkit.cmd video-timeline` (`63.100 s, 36 clips, 0 issues`), `video-build --lint-only` (`exit 0`), `S02`, `S05`, `S11` đã xuất lại và kiểm mắt `100%`. |

---

## 1. Đánh giá Điều hành (`L3 Qualitative`) & Báo cáo từ 5 Vai Phản biện Độc lập (`RULE-07-NO-RUBBER-STAMP`)

- **Ranh giới Giai đoạn (`Idea Stage` vs `Build Stage`):** Các điều kiện `chờ dựng` (cụ thể là **lệch tỷ lệ `AMN-13/pack.json` `1920×1080` khi áp lên `1080×1920` đã ghi nhận tại `06` §3.1** làm `source_line` mặc định ở `y = 90–111 px` và phụ đề preview cháy ở `y = 1685–1714 px` cỡ `~19 px`, tinh chỉnh vị trí nhãn bản đồ `S03` nếu cần, cùng đo kiểm loudness `-14.0 LUFS / <= -1.0 dBTP` và kiểm điện thoại) thuộc **Tầng 8 (`chờ dựng`)**, **không** tính là lỗi chặn `QG-7`.
- **Điểm mạnh cốt lõi:**
  1. Thiết kế phễu `D-088` sắc gọn (`short/03` $\rightarrow$ `S01–S11`) qua câu chuyện nguồn gốc `3` quốc gia của `K-50M`, thay vì nhồi `18` súng vào `60 s`.
  2. Tuân thủ chặt `[BAN-06]` trên `VA-41` (`S07` scrim che phần chú giải controls, `S08` cắt riêng đoạn văn `67.a`).
  3. Thẩm mỹ *Dark Cinematic & Subject First* (`D-217`, `BP-05`): nền `#0F1216`, đường kẻ `#D6A84E`, tách nền `M79` `birefnet-general` trên `S10`, `0` đóng hộp thừa.
  4. Cải tiến văn nói `D-218` (`05 v1.2`): chuỗi setup–callback–payoff `"family resemblance?"` (`T01`) $\rightarrow$ `"yet another relative"` (`T06`) $\rightarrow$ `"Well... [chuckles] that's quite a family tree!"` (`T07`, `3.52 s` trên `Eleven v4`).

<!-- REQUIRED: FIVE_ROLE_REVIEWS -->

### Vai 1: Thẩm tra viên Dữ kiện, Sự thật & Quy gán Văn nói (Fact, Evidence & Spoken Attribution Auditor)
<!-- REQUIRED: FACT_AUDIT_REPORT -->
- **Đối chiếu `05_SCRIPT.md` (`T01..T12`) & Nhãn hình `06`/`preview/` với `02_SOURCE_DOSSIER.md` (`F-05`, `I-01`, `[G-3]`, `SRC-571`, `SRC-582`, `SRC-583`):**
  - `B01–B03` (`T01–T06`): Mốc `1941` (`PPSh-41`), `China Type 50` (không gán năm `1950` bịa đặt), `Z1 workshop 1962`, `France's MAT-49` đều `ENTAILED` trực tiếp bởi `F-05` (`SRC-571` & `SRC-583` tr. `65, 81–82`; `SRC-582` tr. `69`). Không có mô tả gia công/cắt nòng cơ khí (`[BAN-06]` sạch).
  - `B04–B05` (`T07–T10`): Dẫn `DIA` p. `81` (`VA-41`, `SRC-583` tr. `81`) chính xác; `T10` (`"The records don't settle how many were made"`) giữ nguyên `[G-3]` không bịa tổng sản lượng xưởng `Z1`.
  - `B06` (`T11–T12`): Kết nối `I-01` hợp lệ, không nâng cấp thành so sánh vũ khí bên nào tốt hơn.
  - **Sửa lỗi Vòng 1:** Nhãn `"CHINA · LICENSED COPY"` trên `S05_preview.jpg` (`ERR-02` `Major`) đã được đổi thành **`"CHINA · PRC COPY"`** bám sát nguyên văn `SRC-583` (`p. 81`: *"PRC type 50 submachinegun (itself a copy of the Soviet PPSh-41)"*); Visual Cue `B03` trong `05_SCRIPT.md` dòng 59 cũng đã xóa năm `1950` thành `1941 -> China Type 50 -> 1962` (`ERR-03`).
- **`[RED-03]` & Spoken Attribution Alias:** Không có suy diễn tâm lý hay lời chứng giả; quy gán nói (`"a Defense Intelligence Agency recognition guide"`, `"The records"`) tự nhiên, không chứa mã nội bộ `F-nn`/`VA-nn` trên audio hay khung hình.

### Vai 2: Nhà phê bình Giữ chân, Tự sự & Văn nói cho Tai nghe (Retention, Narrative & Ear-Readiness Critic)
<!-- REQUIRED: NARRATIVE_CRITIC_REPORT -->
- **Cầu nối Packaging $\rightarrow$ Mở đầu (`01 v1.2`, `short/03 v1.2`):** Tiêu đề khóa *Why This 1962 Gun Had Traces of 3 Countries* (`44` ký tự) được `S01` (`1941 vs 1962`, `PPSh-41` trên vs `K-50M` dưới) + `T01–T02` đáp ứng ngay trong `0–7.4 s`.
- **Kiểm định `D-218` (Cold Read + Expressive Read qua 8 chiều nghệ thuật trên `05_SCRIPT.md v1.2`):**
  1. *Narrative Connectivity:* Liên kết câu–ý qua câu hỏi (`T01->T02`), niên đại (`T03->T04`), địa bàn (`Vietnam` -> `North Vietnam's Z1`), quan hệ (`yet another relative` -> `family tree`) và xác chứng (`American record, too` -> `Page 81` -> `don't settle... do trace`).
  2. *Natural Spoken Language:* Dùng contractions tự nhiên (`Vietnam's`, `That's`, `there's`, `don't`, `You'll`), độ dài câu biến thiên (`4–15` từ).
  3. *Narrator Personality:* Đúng chất *Natural Amused Storyteller* — tò mò, tinh mắt, trò chuyện thoải mái.
  4. *Emotional Range:* Chuyển mượt từ ngạc nhiên (`T01–T02`), kể (`T03–T05`), bật ý duyên (`T06–T07`), điềm tĩnh (`T08–T10`) đến ấm áp mời gọi (`T11–T12`).
  5. *Entertainment Value:* Trải nghiệm "khớp mảnh ghép" lịch sử rõ ràng mà không giật gân chiến tranh.
  6. *Humor & Wit Opportunities:* Chuỗi `"family resemblance"` $\rightarrow$ `"yet another relative"` $\rightarrow$ `"Well... [chuckles] that's quite a family tree!"` duyên dáng, phi bạo lực (`0` đùa cợt thương vong); `[chuckles]` `T07` (`3.52 s`) đã audition sạch trên `Eleven v4`.
  7. *Setup, Payoff & Callback:* Callback chặt ở đầu–giữa (`T01` $\rightarrow$ `T07`) và kết (`T11` `"that collection"` $\rightarrow$ `T12` tiêu đề tập dài).
  8. *Performability:* Câu `T09` (`15` từ) đã thu đo thật (`6.32 s`, `0` lỗi giải mã), giữ nguyên không retime lại vô ích.
- **Phúc kiểm Giả định Khán giả & Chứng cứ (`AA-01..AA-24`, [D-160](../../../../../../Decisions/D-160_channel-wide-audience-assumption-audit-aa01-to-aa12.md)):** `AA-02` (`Function-First`: *"Soviet PPSh-41 submachine gun"*, *"MAT-49 (Sliding wire stock)"*), `AA-07` (`S01`, `S03`, `S07`, `S08`), `AA-19` (`[G-3]`), và `AA-22/23` (`12/12` lời khớp `100%` `05b` & `VP-040_en/timeline.json` = `63.10 s`; bảng `§1/§2b` của `05` & `04` đã đồng bộ xong ở `ERR-03`).

### Vai 3: Người bảo vệ Tầm nhìn Đạo diễn & Bản đồ Khoảng lặng (Director Vision & Silence Guardian)
<!-- REQUIRED: VISION_GUARDIAN_REPORT -->
- **Độ khớp `short/03_DIRECTOR_BLUEPRINT.md` (`HG-1`):** Giữ trọn định hướng *Illustrated Military Field Guide / Observation-led Discovery*, bảng màu *Battlefield Bronze* (`#0F1216`, `#F2EFE6`, `#D6A84E`, `#C46C4A`), `1` focal point mỗi trạng thái chính, `0` `skeletal animation`.
- **Voice, Âm thanh & Khoảng lặng (`06b v1.0`):** `12/12` tệp MP3 `Chuck Miller` (`54.00 s` thoại thô) + `3` nhịp mở/giữ chủ đích (`S01` `0.60 s`, `S07` `0.90 s`, `S11` `1.86 s`) = `63.10 s` khớp dải `60–75 s`. `BGM-24` (`0–53.3 s`, `-14 dB`) crossfade `BGM-23` (`53.3–63.1 s`, `-13 dB`), `SFX-25` `-36 dB`, `0` tiếng súng nổ (`[BAN-06]`). Kiểm âm thanh hỗn hợp cuối và nghe điện thoại giữ ở **`chờ dựng`** Tầng 8.
- **Kết thúc & Phễu (`D-088`):** `S11` đặt tiêu đề tập dài + `Watch via Related Video below` + mũi tên + `1.86 s` tĩnh cuối ở `y <= 1100 px`.

### Vai 4: Kỹ sư Khả thi Sản xuất, Khung hình & Xem Tắt tiếng (Production Viability, Frame & Mute-Comprehension Engineer)
<!-- REQUIRED: PRODUCTION_VIABILITY_REPORT -->
- **Kiểm tra `F-1..F-4` trên `11/11` `preview/S01..S11_preview.jpg`:**
  - `S01` (`PL-501`): Đối xứng trên–dưới `VA-08` vs `VA-07` (`contain`), đọc rõ `"HISTORICAL COMPARISON · NOT TO SCALE"` & `"1941 vs 1962"` khi tắt tiếng.
  - `S02` (`PL-502`): `VA-08` trên nền tối mờ `VA-08` (`ERR-03` đã gỡ `VA-05`), `Photo: National Museum of Scotland (CC0)`, `"PPSh-41 Submachine Gun"`.
  - `S03` (`FX-08`): Bản đồ tối `USSR -> China (Type 50) -> Hanoi (1962)`, biên giới nét đứt (`D-108`), hiện đủ **`HOÀNG SA (PARACEL)`** & **`TRƯỜNG SA (SPRATLY)`** (`D-147`), `0` năm `1950`. *(Ghi nhận phụ `chờ dựng`: dịch nhẹ dòng subtitle bản đồ khỏi biên `50°N` / `(SPRATLY)` khỏi nét bờ nếu cần khi xuất `.mkv`.)*
  - `S04` (`PL-504`): `VA-07` `contain` sắc nét trong quầng sáng vàng đồng nhẹ, `"NORTH VIETNAM · Z1 WORKSHOP (1962)"` & `"Compact barrel shroud · 35-round box magazine"`.
  - `S05` (`PL-505`): Trục dọc vàng đồng phân biệt nét liền vs nét đứt terracotta `FRANCE · INFLUENCE MAT-49 (Sliding wire stock)`; sau Vòng 2 đã xác nhận nhãn **`"CHINA · PRC COPY"`** (`ERR-02` `Đã sửa`).
  - `S06` (`PL-506`): 3 tia hội tụ `"Quite a Family Tree"` khớp `T07` `[chuckles]`.
  - `S07` (`PL-507`): Toàn trang `VA-41`, scrim tối che phần chú giải `STOCK CATCH / SELECTOR / SHORT RECEIVER`, viền đồng rọi `"Figure 42. North Vietnamese K-50M submachinegun."`.
  - `S08` (`PL-508`): Trích đoạn văn `67.a` với dải tô vàng đồng trên câu về `PRC type 50 / PPSh-41`, tách `100%` khỏi sơ đồ controls.
  - `S09` (`PL-509`): Đối sánh `VA-07` + `Figure 42` + hai vế `"CONFIRMED IN ARCHIVES"` vs `"EVIDENCE BOUNDARY"` (`[G-3]`).
  - `S10` (`PL-510`): Lưới 5 hiện vật sạch nền `M14` (`VA-25`), `AK-47` (`VA-27`), `M79` cutout `birefnet-general` (`VA-29`), `B40/B41` (`VA-32`), và full thân mũi-buồng lái `B-52D #689` (`VA-40` `contain`, không zoom mũi bom) kèm đủ credit & `"Not to scale"`.
  - `S11` (`PL-511`): Cặp `VA-08` + `VA-07` trên nền tối mờ `VA-08` (`ERR-01` đã gỡ `VA-40`), `Photos: Natl. Museum of Scotland (CC0) & Captured K-50M (PD)`, tựa lớn tập dài + mũi tên `Watch via Related Video below` chừa trống đáy `y > 1100 px`.
- **Kiểm tra `CR-08` & `CR-09` (`craft_signals.py`):** Cả hai tín hiệu đều **`JUSTIFIED`** (cấu trúc đơn hiện vật `K-50M` của `short/03`, cặp đối xứng `0–7.4 s` mở màn `B01`).
- **Tắt tiếng (`M-5`) & Bàn giao `chờ dựng` Tầng 8:** `S01` + `S03` truyền đạt rõ khi tắt tiếng; hạng mục **`chờ dựng`** quan trọng nhất giao Tầng 8 / Owner chốt ở `HG-2` là **tinh chỉnh tham số `subtitles` & `source_y` của `pack.json` cho khung `1080×1920`** (đưa phụ đề to dễ đọc trong safe zone `y <= 1360 px` và đưa `source_line` xuống vùng an toàn, không ảnh hưởng `VP-039_en` bản dài).

### Vai 5: Chuyên viên Chính sách Nền tảng, Bản quyền & Chống Slideshow (Platform Policy, Rights & Anti-Slideshow Specialist)
<!-- REQUIRED: POLICY_COPYRIGHT_REPORT -->
- **Phân loại tư liệu (`T1–T6`, `0` `T7`) & Pháp lý Bản quyền:** `100%` tài sản hợp lệ từ `MANIFEST.md` (`VA-08 CC0`, `VA-07 PD`, `VA-41 PD-USGov`, `VA-25 CC BY-SA 4.0`, `VA-27 CC BY-SA 4.0`, `VA-29 PD`, `VA-32 CC BY 2.0`, `VA-40 CC BY-SA 2.0`, `FX-08 T4`), `0` `VA-01/06/22/34/42/43`, `0` ảnh `C1` sách thương mại. Lỗi `ERR-01` (`VA-40` thiếu ghi công `M J Richardson` trên `S11`) đã đóng triệt để ở Vòng 2 bằng cách bỏ `VA-40` khỏi `PL-511`/`S11` và đối chiếu `asset-register.md`, `timeline.json` & `S11_preview.jpg`.
- **Âm thanh, Minh bạch AI & Chống Slideshow:** `BGM-23/24` & `SFX-04/05/25/28/51` in stock (tự tạo `D-100`). Không lặp `info-card` slideshow; khai báo AI (`ElevenLabs Chuck Miller`, nhạc/SFX AI) & `Research Notes` (`long/en/publish/Episode-Research-Notes.md`) được áp vào `Publish-Pack.md` tại Tầng 8 (`D-033`, `QG-8`).

---

## 2. Bảng Tổng hợp Khuyết tật & Kết quả Phúc kiểm Vòng 2 (6-Field Defect Log — `RULE-07-DEFECT-SCHEMA`)

<!-- REQUIRED: DEFECT_LOG_TABLE -->
<!-- FIELD_SCHEMA: Error_ID, Location, Reviewer_Role, Severity (Critical/Major/Minor), Defect_And_Mechanism, Consequence, Proposed_Fix, Trade_Off, Status -->

| Mã lỗi | Vị trí (`Beat` / `Shot` / `Line`) | Vai phản biện | Mức độ (`Critical` / `Major` / `Minor`) | Mô tả lỗi & Cơ chế gốc | Hệ quả nếu giữ nguyên | Biện pháp xử lý đã thực thi & Phúc kiểm Vòng 2 | Đánh đổi (Trade-off) | Trạng thái |
| :---: | :--- | :---: | :---: | :--- | :--- | :--- | :--- | :---: |
| **`ERR-01`** | `S11` (`PL-511`, `timeline.json:298`, `06:45`, `asset-register.md:24`) | Vai 5 | `Critical` | `06` và `asset-register.md` khai báo `PL-511` dùng `VA-40 (CC BY-SA 2.0, M J Richardson)` (lớp nền mờ), nhưng `S11.source` và `S11_preview.jpg` không ghi công `M J Richardson (CC BY-SA 2.0)`. | Vi phạm điều kiện ghi công `CC BY-SA 2.0` (`02_EVIDENCE_RULES.md` §3.1). | Đã gỡ `VA-40` khỏi nền `PL-511` (dùng `VA-08 CC0`), cập nhật `asset-register.md` (`PL-511`: `VA-08 + VA-07`) & `06` `S11`, xuất lại `S11_preview.jpg` (`Photos: Natl. Museum of Scotland (CC0) & Captured K-50M (PD)`). **Vòng 2 (`e7316166`): Verified khớp 1:1.** | Giữ credit `S11` gọn cho màn hình dọc mà sạch quyền 100%. | `🟢 Đã sửa` |
| **`ERR-02`** | `S05_preview.jpg` (`PL-505`) | Vai 1 & 4 | `Major` | Nhãn đồ họa trên `PL-505` ghi `"CHINA · LICENSED COPY"`, vượt quá `02_SOURCE_DOSSIER.md` (`F-05`) / `SRC-583` (`p. 65, 81`: *"PRC type 50 submachinegun (itself a copy...)"* — không có chứng cứ nhượng quyền *licensed*). | Vi phạm `[RED-01]` (Source Entailment). | Đã sửa nhãn trên `PL-505` thành **`"CHINA · PRC COPY"`**, dựng lại frame `29.5 s` via `vidkit video-frame` & xuất `S05_preview.jpg`. **Vòng 2 (`e7316166`): Verified mắt đọc sạch.** | Không có đánh đổi bất lợi. | `🟢 Đã sửa` |
| **`ERR-03`** | `05_SCRIPT.md:12,29-31,42-85,96-99`, `04`, `06:36`, `TRACKING.md:28` | Vai 1 & 2 | `Minor` | Còn sót vector `check_narration.py` & khung giờ cũ (`68 s`) ở `05`, số `62.60 s` cũ ở `04`, Visual Cue `B03` `1950` ở `05:59`, `VA-05` chưa đăng ký ở `06:36` (`S02`), và trạng thái `TRACKING.md`. | Bất nhất truy vết giữa `04`, `05`, `06` và bảng tiến độ. | Đã gỡ `VA-05` khỏi `PL-502/PL-505` (`S02` dùng `VA-08` nền mờ, xuất lại `S02_preview.jpg`), đồng bộ `05` (`vector 4 10 0 14...`, `B03` `China Type 50`, `63.10 s`), `04` (`63.10 s`) và cập nhật `TRACKING.md`. **Vòng 2 (`e7316166`): Verified 0 phát sinh lỗi mới.** | Tăng độ nhất quán hồ sơ tiền kỳ. | `🟢 Đã sửa` |

---

## 3. Khuyến nghị Quay lui & Nhật ký Khắc phục (Backtrack Routing & Resolution)

<!-- REQUIRED: BACKTRACK_EVALUATION -->
- [x] Không cần quay lui cấu trúc Tầng 1–4 (`ERR-01..ERR-03` đã được đóng trực tiếp tại `VP-040_en`, `04`, `05`, `06`, tái xuất `S02/S05/S11_preview.jpg`, dựng lại `06_VISUAL_STORYBOARD_review.html` `11/11` khung và **phúc kiểm độc lập Vòng 2 đạt `0` lỗi mở**).
- [ ] **Quay lui về Tầng 1 (`QG-1`):** Lệch Packaging / `Narrative Engine` / `Mandatory Counter-Evidence` / Góc tiếp cận.
- [ ] **Quay lui về Tầng 2 (`QG-2`):** Thiếu dữ kiện, thiếu `Spoken Alias` / `Storytelling Fuel (SF-n)` hoặc thủng `[VISUAL-GAP]`.
- [ ] **Quay lui về Tầng 3 (`QG-3`):** Hỏng bản đồ Open-Loop / Silence Map hoặc chệch tầm nhìn `HG-1`.
- [ ] **Quay lui về Tầng 4 (`QG-4`):** Vỡ cấu trúc phân đoạn hoặc mất cân đối thời lượng Beat.
- [ ] **Quay lui về Tầng 5 (`QG-5`):** Thoại mang giọng văn viết/bách khoa, thiếu tương phản độ dài câu hoặc lặp cụm gán nguồn `[I-n]`.
- [ ] **Quay lui về Tầng 6 (`QG-6`):** Lỗi khung hình preview, bản đồ tĩnh/không tự hiểu khi tắt tiếng, hoặc hộp chữ `info-card` lặp lời thoại.

---

## 4. Rà soát Khớp nối Cổng QG-7 (Evaluation Matrix — 1:1 Rule Binding)

<!-- REQUIRED: QG7_EVALUATION_CHECKLIST -->
- [x] `[QG7-CRIT-1]` (`[RULE-07-INDEPENDENCE]`, `[RULE-07-IDEA-LEVEL]`, `[RULE-07-NO-RUBBER-STAMP]`): Đã chạy phản biện độc lập ngữ cảnh Vòng 1 + Phúc kiểm Vòng 2 qua subagent `e7316166-d9f3-48b2-86ac-71eecea604d6` (read-only), công khai rõ cùng họ mô hình; 5 vai dẫn đủ Beat/Shot/Claim/Asset + `check_narration.py`, `craft_signals.py`, `check_stock.py`, `strip_voice_tags.py`, `storyboard_html.py` và tách bạch các hạng mục `chờ dựng` (`pack.json` `9:16` subtitle/`source_y`).
- [x] `[QG7-CRIT-2]`: Kịch bản `05 v1.2` đạt Cold Read & Expressive Read theo `D-218` (8 chiều nghệ thuật, `Natural Amused Storyteller`, `[chuckles]` `T07` `3.52 s` audition sạch) và `D-160` (`AA-01..24`, `0` lỗ hổng hiểu mức `High`, khớp `100%` `63.10 s` / `12/12` MP3 đo thật).
- [x] `[QG7-CRIT-3]` (`[RULE-07-DEFECT-SCHEMA]`, `[RULE-07-ZERO-TOLERANCE]`): Đã ghi đủ `ERR-01..ERR-03` theo bảng 6+ trường; `100%` lỗi `Critical`, `Major`, `Minor` đã chuyển sang `🟢 Đã sửa` và được phúc kiểm độc lập ở Vòng 2 (`0` lỗi mở).
- [x] `[QG7-CRIT-4]` (`[RULE-07-RED-LINES]`): `0` vi phạm `[RED-01..04]` / `[BAN-06]` / `[G-3]`, `0` `T7`, `0` thao tác/zoom controls `VA-41`, `100%` tài sản sạch quyền (`PD/CC0/CC BY/CC BY-SA`) và khớp ghi công sau khi sửa `ERR-01` & `ERR-02`.
- [x] `[QG7-CRIT-5]`: `S01` & bản đồ `S03` (`FX-08`, nét đứt `D-108`, đủ `Hoàng Sa` / `Trường Sa` `D-147`) tự hiểu khi tắt tiếng; `0` thẻ slideshow lặp thoại; vùng `Related Video` `S11` thoáng sạch. *(Phương án điều chỉnh `pack.json` phụ đề/`source_y` cho khung `1080×1920` trình Owner chốt trước khi dựng ở Tầng 8.)*
- [x] `[QG7-CRIT-6]` (`Niche Public Research Notes`): Dùng chung [`long/en/publish/Episode-Research-Notes.md`](../../long/en/publish/Episode-Research-Notes.md) đã hoàn chỉnh cho `EP-01` (sạch mã nội bộ khi xuất `short/en/publish/Publish-Pack.md` ở Tầng 8).
- [x] `[QG7-CRIT-7]` (`Long Moving Preview`): `N/A — Bản Short 9:16` (`11/11` khung `1080×1920` đã dựng thật từ `VP-040_en` & kiểm `video-build --lint-only` `exit 0`).
- [ ] `[QG7-CRIT-8]` (`[RULE-07-HUMAN-GATE-2]`): **Chờ Owner (`Nathan Tran`)** kiểm tra [`06_VISUAL_STORYBOARD_review.html`](06_VISUAL_STORYBOARD_review.html) + báo cáo này, chốt lựa chọn vị trí phụ đề / `source_y` cho khổ `9:16` (`06` §3.1), và ký duyệt 🔴 **`HG-2`** trước khi chạy `vidkit video-make VP-040_en` ở Tầng 8.

### Quyết định của Hội đồng Phản biện (`QG-7 Verdict`)
- **Kết luận của Hội đồng (sau Phúc kiểm Vòng 2):** `🟢 PASS (QG-7)`
- **Ngày ra quyết định:** 2026-12-14

---

## 5. Phê duyệt Cổng Cứng của Người phụ trách (Owner Sign-off — 🔴 HG-2)

<!-- REQUIRED: OWNER_HG2_BLOCK -->
- [ ] Phê duyệt Gói Tiền kỳ Bản ngắn `9:16` (`short/04 v1.1`, `short/en/05 v1.2`, `05b v1.2 12/12`, `06 v1.0`, `06b v1.0`, `11/11` khung `06_VISUAL_STORYBOARD_review.html`) và phương án chỉnh `subtitles`/`source_y` cho `1080×1920` để mở khóa Tầng 8 (`validate-production`: dựng `.mp4/.mkv` chính thức `VP-040_en` và trình kiểm tra điện thoại 🔴 `HG-3`).
- **Ý kiến chỉ đạo của Owner:** Chờ phản hồi của Owner.
- **Ngày duyệt:** TODO (chờ ký)
- **Người duyệt:** Nathan Tran
