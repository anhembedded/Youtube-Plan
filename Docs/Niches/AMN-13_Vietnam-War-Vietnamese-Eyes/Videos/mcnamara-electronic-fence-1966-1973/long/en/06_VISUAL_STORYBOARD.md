# 06 — Phân cảnh & Thiết kế Hình ảnh (Visual Storyboard — Bản dài 16:9)
<!-- LAYOUT: SECTIONS — không dùng bảng Markdown; dùng tiểu mục `###` và gạch đầu dòng (D-237, tables_to_sections.py) -->

<!-- SCHEMA: VISUAL_STORYBOARD_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, LANG_ROLE, NICHE_NAME, DATE, STATUS -->
- **Video:** The Billion-Dollar Electronic Fence That Was Fooled by a Transistor Radio (`mcnamara-electronic-fence-1966-1973`)
- **Định dạng:** Bản dài `16:9` (`1920×1080`, `30 fps` · tham chiếu chuẩn thực thi [`EP-06` `VP-042_en`](../../../tanks-and-armored-vehicles-of-vietnam-war/long/en/06_VISUAL_STORYBOARD.md))
- **Hồ sơ Phong cách & Tham chiếu Kênh:** [`03_STYLE_GUIDE.md`](../../../../rules/03_STYLE_GUIDE.md) (*Obsidian `#0E1217` / `#0F1216`, Ivory `#F4F1EA`, Bronze `#D4A34E`, Coral `#D94B34`, chuẩn **`Subject First — Container Last`** & **`0` side-blur***, [D-217](../../../../../../Decisions/D-217_amn13-dark-cinematic-baseline-and-anti-container-principles.md)) & [`Channel/Best-Practice-Visuals/README.md`](../../../../Channel/Best-Practice-Visuals/README.md) (`BP-01..BP-07`).
- **Tài liệu nguồn đồng bộ:**
  - Script & Audio (`QG-5`): [`05_SCRIPT.md`](05_SCRIPT.md) (`v1.6`, `3,528` từ) & [`05b_VOICE_PRODUCTION.md`](05b_VOICE_PRODUCTION.md) (`v1.6`, `272` clip `T01..T272`, `165` có tag / `107` không tag, `~24:15.8` VO thuần ước tính @`145.4 WPM` mốc tạm *Chuck Miller* — **chưa đo take thật `Michael Tran`**)
  - Kho tư liệu (`QG-2b`): [`assets/MANIFEST.md`](assets/MANIFEST.md) (`7` clip `VF-01..VF-07` `PD-USGov`, `23` ảnh `VA-01..VA-22, VA-24` `PD / CC0 / CC BY / CC BY-SA`)
  - Thiết kế âm thanh (`QG-6b`): [`06b_AUDIO_DESIGN.md`](06b_AUDIO_DESIGN.md) (`S01..S30`, đã bỏ SFX nổ/máy bay giả trên footage câm theo kỷ luật `EP-06`)
- **Ngôn ngữ kịch bản gốc (Baseline Language):** Tiếng Anh <!-- ENUM: "Tiếng Anh", "Tiếng Việt" theo D-127 -->
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes
- **Ngày lập:** `2026-12-20` <!-- FORMAT: YYYY-MM-DD -->
- **Quản lý phiên bản (`Versioning`):** `ARTIFACT_VERSION: 1.2` · `UPSTREAM_VERSIONS: 01 v1.0, 02 Fast-Track [PREC-02], 03 v1.0, 04 v1.0, 05 v1.6, 05b v1.6` · `LAST_VALIDATED: 2026-12-20 (desk review nội bộ; chưa chạy parser/render)`
- **Cổng chất lượng:** `QG-6` (sau khi đạt chuyển sang Hội đồng 5 vai `QG-7` trước khi trình 🔴 **HUMAN GATE 2**)
- **Trạng thái:** ⏸️ **Needs Re-time vs. `v1.8`** (`05/05b` đã lên **`v1.8`**: `2,619` từ, `239` clip `T01..T239`, `~18:00.7` VO ước tính; mọi neo `T01..T273` / `SIL-01..35` của `v1.6.2` bên dưới **không còn hiệu lực** — chỉ giữ nguyên kho tư liệu `VF-01..VF-07` + `23` ảnh và quy tắc `D-217`, `0` side-blur, `VF-04 mute`, chờ gen take thật `Michael Tran` để căn lại timeline `0.01 s`)

---

## 1. Nguyên tắc Thị giác & Thực thi (`RULE-06-PRODUCTION-GROUNDING` & `EP-06 Craft Bar`)

1. **Tỷ lệ khung `VF-01..VF-07` (`320×240`, `4:3`) & `0` Side-Blur:** Toàn bộ `7` clip `PD-USGov` (`~10.5` phút) hiển thị trong cửa sổ lưu trữ đúng tỷ lệ `4:3` trên nền **`#0E1217`** thuần hòa mép ngang mịn (**bỏ `100%` *side-blur***), kèm pill badge **`ARCHIVAL FILM`** khóa lớp `dz=0.0`.
2. **Đa dạng chuyển động Camera (`MO-13` safe) & Chống đóng hộp:** Xoay vòng **`PAN_LR` / `PAN_RL` / `TILT_UP` / `ZOOM_OUT` / `SLOW_IN` / `STATIC_HOLD`** (`<= 1.045x` với ảnh toàn cảnh để không cắt mất hiện vật); tách `100%` chữ, nhãn nguồn và pill badge ở lớp **`Editorial Overlay` (`dz=0.0`)**. Không đóng hộp card cho từng hiện vật đơn lẻ (`D-217`).
3. **Bản đồ `T4` định vị lịch sử khái quát & `D-147`:** `S08` (rào vật lý DMZ vs. mạng cảm biến Lào) và `S11` (định vị địa lý rộng `Nakhon Phanom`, không sơ đồ hoạt động) dùng nền **`#0E151E`** / bờ tiết chế **`#D2A354`** / viền `dashed`, mở dần **`3` stage** tách `Editorial Overlay` (`dz=0.0`), luôn giữ **`Hoang Sa (Paracels)` / `Truong Sa (Spratlys)`** sạch chữ.
4. **Toàn vẹn chứng cứ, `NO-HUMOR ZONE` & Sạch SFX:** `0` ảnh AI giả tư liệu (`T7`). Bản đầu vào báo đã loại `VF-08` (*1957 Georges Bank*). **Chỉ duy nhất `S15` (`VF-01`, `8–12 s`) bật tiếng gốc lịch sử** (`-6 dB` + limiter, nhãn `"Archival Audio · U.S. DoD DIMOC"`); `VF-02..VF-07` **`mute`** (đặc biệt `VF-04` bắt buộc `mute` theo `[BAN-02]`/`[BAN-05]`). **Tuyệt đối `0` SFX súng/nổ/máy bay giả trên footage câm.** Khép tông hài bằng khoảng chuyển trung tính trước `B09`, `B11`, `B15`, `B19`.
5. **Tách riêng 2 cảnh kết chuẩn `EP-06`:** **`S29` (`Selected Sources`, `11 s`, `VO=N/A`)** trên nền `#0F1216` và **`S30` (`Native End Screen`, `15 s`, CTA T273 đề xuất)** chừa sạch vùng phải `x > 640` cho thẻ YouTube.
6. **Ghi công & `LOW-RES`:** Mọi ảnh `CC BY` / `CC BY-SA` (`VA-09..VA-12`, `VA-16..VA-20`) hiển thị credit gọn góc dưới; toàn bộ `VF-01..VF-07` được gắn nhãn `CONDITIONAL` để ưu tiên nâng bản master `.mpeg` trước render cuối nếu cần.

---

## Experience contract v1.2 — Silence is a scene, not a gap

- **Dự toán đồng bộ:** 3,528 từ / 272 clip VO gốc @145.4 WPM (~24:15.8) + 99.6s khoảng không lời mục tiêu (35 cue SIL-01–SIL-35) + 12s insert không narrator + 11s nguồn + 15s end screen = ~26:33. Đây là cửa sổ planning, không phải runtime đã đo. Silence cue được neo theo T-ID; nếu take đã có khoảng nghỉ đủ thì chỉ thêm phần thiếu, không kéo dài gượng. Không lấy độ dài cảnh làm lý do kéo ảnh đứng im hoặc tăng tốc đọc. Nếu nhịp cần khác, chỉnh sau audition đồng bộ cả 2 file/timeline.
- **Cảnh không lời thật sự:** SIL-08 (khán giả tự nghe/đoán trong ví dụ phòng ngủ), SIL-16 (chuyển từ máy tính sang ký ức con người), SIL-17 (lắng sau câu nhắc thương vong), SIL-23/SIL-24 (radio callback → nhân văn), SIL-25 (thành ngữ), SIL-27 (hai điểm nhìn), SIL-33/SIL-35 (danh hiệu/kết). Đây là những câu chuyện hình/nhạc tự kể, không phải tĩnh hình để lấp thời lượng. Không narration/caption chép VO, không lấp mọi khoảng im bằng SFX. Trong hold, để footage thật chuyển động hoặc dùng 1–2 shot đối lập có ý đồ, không chuyển động giả do zoom lặp.
- **Nhịp trong scene:** S01–S30 là cụm cảnh vĩ mô, không phải 30 ảnh giữ suốt 25 phút. Cut theo thay đổi ý câu; thường ~3–8s cho một ảnh/chi tiết nếu không có lý do giữ, footage thật có thể dài hơn nếu diễn tiến tự nhiên; hold SIL-ID là ngoại lệ có ý đồ, không cắt máy móc mỗi 3s. Không thỏa hiệp bằng ảnh/stock sai bối cảnh; nếu thiếu tài sản, tìm/generate minh họa thiết kế rõ nhãn và duyệt; không bịa tài liệu lịch sử.
- **CTA có lời, không phá payoff:** S30, sau T272 + SIL-35 và nguồn. Đề xuất T273 (B22, Michael Tran, file `T273_narrator_b22_01.mp3`); giữ nguyên T01–T272. Lời copy-ready:
  ```text
  [warmly] For more history through Vietnamese eyes, subscribe to Where They Stood. See you next time.
  ```
  Khoảng 6–7s, nằm trong 15s S30, không kéo end screen. **Tổng cộng `2` CTA theo yêu cầu Owner:** **(1) Early Soft CTA** gắn tự nhiên ngay cuối `T21` tại `S05` (*"If you enjoy history told from both sides, subscribe to Where They Stood — you'll be right at home here."*, không cắt mạch câu chuyện, chỉ hiện chữ `SUBSCRIBE` nhỏ tinh tế góc dưới rồi quay thẳng về `T22`); **(2) Closing CTA** tại `T273` (`S30`, giữ nguyên T01–T272, chỉ hiện native End Screen sạch). Chờ audition & Owner duyệt chi phí gen batch TTS trước khi chạy.
- **Chất lượng trải nghiệm:** bản nháp phải nghe được nhạc chuyển động thật, đoạn nghỉ có cảm giác chứ không chỉ “-dB”, tiếng gốc không bị narration/bgm đè. Kiểm xem 1x không nhìn timecode: có đoạn khán giả tự khám phá, tự cười, tự suy ngẫm? Nếu không, QG-6 chưa đạt.

## 2. Phân cảnh Chi tiết từng Shot (`9` trường parser · `S01..S30` · `0:00 – 26:33` dự kiến)

### `S01`
- **Khớp Beat & Cụm từ neo:** B01 (`T01–T02`) · *"What could a little radio possibly have to do with a billion-dollar military project?"*
- **Thời lượng (`Window & ~s`):** 0:00 - 0:15 (~14.5s; ước lượng theo VO + khoảng không lời)
- **Cỡ cảnh & Bố cục:** ECU → CU · `VA-11` lệch trái trên nền `#0E1217`, khoảng thở tối bên phải
- **Nội dung Hình ảnh & Lớp Chữ trên hình:** Cận chiếc đài bán dẫn `Kensington 1960s` (`VA-11`) · `TEXT: NONE` ở `0–3 s`, sau đó pill `ILLUSTRATIVE OBJECT` + credit `CC BY-SA 2.0` (`dz=0.0`)
- **Mục đích Thị giác:** `[HOOK-CONTRAST]` Tạo tương phản thị giác giữa vật nhỏ đời thường và dự án tỷ đô
- **Chuyển động Máy & Đồ họa:** T01 ECU nút xoay → T02 toàn radio; không lặp zoom cùng ảnh. Cắt theo câu và điểm nhìn, không pan/zoom vô cớ; ưu tiên footage thật, cut có ý nghĩa.
- **Tư liệu Nguồn & Phân loại (`T1`–`T6`):** `[Asset có sẵn: assets/images/VA-11_vintage-transistor-radio-kensington.jpg]` `[T2-ILLUSTRATIVE]`
- **Ánh sáng, Bảng màu & Cue Âm thanh:** Obsidian `#0E1217` + Bronze `#D4A34E` · BGM-23 motif A: plucked soft + air, chỉ mở phrase sau T01; không trailer hit. SFX-54 chỉ trên VA-11, ngắn 0.4–0.7s; không giả radio liên lạc. Room tone tùy cần. **Khoảng không lời:** `SIL-01` trước T01 0.5s — ECU nút xoay rồi lộ dáng chiếc radio; không chữ lớn, không thông tin đáp án.
- **Chuyển cảnh & Kiểm tra Safe Zone:** Hard Cut · Vùng phụ đề đáy sạch

### `S02`
- **Khớp Beat & Cụm từ neo:** B01 (`T03–T07`) · *"Some Vietnamese veterans later told a story that linked a radio like that to an Ameri"*
- **Thời lượng (`Window & ~s`):** 0:15 - 0:45 (~30.1s; ước lượng theo VO + khoảng không lời)
- **Cỡ cảnh & Bố cục:** MS · Cửa sổ `4:3` thuần `VF-01` (`mute`, `0` side-blur) trên `#0E1217` → `VA-07`
- **Nội dung Hình ảnh & Lớp Chữ trên hình:** Địa hình rừng núi từ `VF-01` (`mute`, loại khung bạo lực) nối ảnh `VA-07` đường Trường Sơn · `TEXT: pill ARCHIVAL FILM · U.S. DoD DIMOC (PD)` (`dz=0.0`)
- **Mục đích Thị giác:** `[PROOF]` Neo bối cảnh thật của tuyến Trường Sơn ngay phút mở đầu
- **Chuyển động Máy & Đồ họa:** T03 contextual archival terrain (không nói đây là đúng nơi giai thoại) → T04–T05 đường rừng → T06–T07 ảnh VA-07; ưu tiên in/out có chuyển động thật. Cắt theo câu và điểm nhìn, không pan/zoom vô cớ; ưu tiên footage thật, cut có ý nghĩa.
- **Tư liệu Nguồn & Phân loại (`T1`–`T6`):** `[Asset có sẵn: assets/clips/VF-01_khe-sanh-dimoc-20051_excerpt.mp4 (mute) + VA-07]` `[T1-ARCHIVE]`
- **Ánh sáng, Bảng màu & Cue Âm thanh:** Archival desaturated · BGM-23 A biến thể sparse; hạ ở T05–T07, không nhịp kích động. Không Foley trên footage; optional room tone SFX-25, chỉ nếu nối take cần. **Khoảng không lời:** `SIL-02` sau T07 2s — Cắt từ tư liệu bối cảnh sang đường rừng VA-07; mắt tự đọc không gian.
- **Chuyển cảnh & Kiểm tra Safe Zone:** Crossfade `0.45 s` · Safe Zone sạch

### `S03`
- **Khớp Beat & Cụm từ neo:** B01 (`T08–T11`) · *"Wait. How can a machine give you such a convincing answer to the wrong question?"*
- **Thời lượng (`Window & ~s`):** 0:45 - 1:15 (~30.1s; ước lượng theo VO + khoảng không lời)
- **Cỡ cảnh & Bố cục:** CU · `VA-12` lệch phải trên `#0E1217`
- **Nội dung Hình ảnh & Lớp Chữ trên hình:** Đài bán dẫn `Topps 6-Transistor` (`VA-12`) mở vòng câu hỏi *"keep that little radio in mind"* · `TEXT: credit "CC BY 2.0"` (`dz=0.0`)
- **Mục đích Thị giác:** `[METAPHOR]` Gieo motif đạo cụ để callback ở `S21` (`B14`) và `S28` (`B20`)
- **Chuyển động Máy & Đồ họa:** T08 radio, T09–T10 đối chiếu rừng/máy tính qua hai cut, T11 radio trở lại. Không giãn hình theo bài đọc. Cắt theo câu và điểm nhìn, không pan/zoom vô cớ; ưu tiên footage thật, cut có ý nghĩa.
- **Tư liệu Nguồn & Phân loại (`T1`–`T6`):** `[Asset có sẵn: assets/images/VA-12_vintage-transistor-radio-topps.jpg]` `[T2-ILLUSTRATIVE]`
- **Ánh sáng, Bảng màu & Cue Âm thanh:** Warm Bronze spotlight · BGM-23 A thưa, suspend ở SIL-03; hồi phrase sau T09. TBD-Focus-air (optional), một swell trừu tượng tại SIL-03 nếu nhạc chưa đủ. **Khoảng không lời:** `SIL-03` sau T08 2.5s — Giữ chiếc radio VA-12 rồi cắt sang vùng rừng tối; chưa trả lời.
- **Chuyển cảnh & Kiểm tra Safe Zone:** Dip to `#0E1217` `0.5 s` · Safe Zone sạch

### `S04`
- **Khớp Beat & Cụm từ neo:** B02 (`T12–T15`) · *"The man behind this vast experiment was America's Defense Secretary, Robert McNamara."*
- **Thời lượng (`Window & ~s`):** 1:15 - 1:40 (~25.2s; ước lượng theo VO + khoảng không lời)
- **Cỡ cảnh & Bố cục:** MCU · `VA-04` toàn ngang → cửa sổ `VF-02` (`mute`, `0` side-blur)
- **Nội dung Hình ảnh & Lớp Chữ trên hình:** Ống nạp cảm biến `Igloo White` (`VA-04`) kèm dòng chữ định nghĩa *Sensor = notices a reading* (`dz=0.0`), nối cảnh nền `VF-02` (`mute`) thay tạm `VA-23` McNamara · `TEXT: pill ARCHIVAL PHOTO · USAF (PD)`
- **Mục đích Thị giác:** `[ORIENTATION]` Giải thích chức năng cảm biến trước thuật ngữ kỹ thuật
- **Chuyển động Máy & Đồ họa:** T12 VA-23 chân dung nếu được xác minh; nếu thiếu dùng tên trên nền bối cảnh chứ không dùng người khác như McNamara. T13 VA-04, T14 giải nghĩa, T15 khung cảnh rừng rộng. Cắt theo câu và điểm nhìn, không pan/zoom vô cớ; ưu tiên footage thật, cut có ý nghĩa.
- **Tư liệu Nguồn & Phân loại (`T1`–`T6`):** `[Asset có sẵn: assets/images/VA-04_igloo-white-sensor-dispensers.jpg | FALLBACK cho VA-23 McNamara: VF-02 (mute)]` `[T1-ARCHIVE]`
- **Ánh sáng, Bảng màu & Cue Âm thanh:** Dark olive–bronze · BGM-23 B discovery, nhịp acoustic nhẹ, tránh lặp đoạn mở. SFX-04 một tick tại định nghĩa thật sự hiện lên; không tick từng câu.
- **Chuyển cảnh & Kiểm tra Safe Zone:** Hard Cut · Chữ không che hiện vật

### `S05`
- **Khớp Beat & Cụm từ neo:** B02 (`T16–T22`) · *"The Air Force's reported tally of trucks destroyed or damaged rose dramatically from "*
- **Thời lượng (`Window & ~s`):** 1:40 - 2:35 (~54.7s; ước lượng theo VO + khoảng không lời)
- **Cỡ cảnh & Bố cục:** Đồ họa full-width → hai cut đối chiếu, không viền vàng
- **Nội dung Hình ảnh & Lớp Chữ trên hình:** Đồ họa định tính “Reported ≠ confirmed” rồi VA-08 đường rừng và ảnh phòng máy/Thái Lan đã xác minh; T21 điểm nhìn Việt Nam. Không dùng số trước xác minh.
- **Mục đích Thị giác:** `[ORIENTATION]` Định vị rõ góc nhìn kênh và hai thế giới song song
- **Chuyển động Máy & Đồ họa:** T16–T18 đồ họa đường báo cáo định tính (chưa dùng số khi chưa kiểm), T19 khoảng suy nghĩ, T20–T21 từng thế giới xuất hiện full-width nối nhau, T22 tên Fisher. Cắt theo câu và điểm nhìn, không pan/zoom vô cớ; ưu tiên footage thật, cut có ý nghĩa.
- **Tư liệu Nguồn & Phân loại (`T1`–`T6`):** `[Asset có sẵn: assets/images/VA-08_ho-chi-minh-trail-003.jpg]` `[T4-EXPLANATORY]` + `[T1-ARCHIVE]`
- **Ánh sáng, Bảng màu & Cue Âm thanh:** Warm shift ở `T21` · BGM-23 B rút nhịp trước câu hỏi; ấm nhẹ T21, không ép cao trào. Không SFX mặc định; tương phản nhạc dừng là cue. **Khoảng không lời:** `SIL-04` sau T19 2.5s — Đường báo cáo đi lên đối chiếu ảnh đường rừng; chữ Reported ≠ confirmed; `SIL-05` sau T22 1s — Cắt khỏi hai điểm nhìn, lộ chương mới.
- **Chuyển cảnh & Kiểm tra Safe Zone:** Crossfade `0.5 s` · Safe Zone sạch

### `S06`
- **Khớp Beat & Cụm từ neo:** B03 (`T23–T29`) · *"By early nineteen sixty-six, Operation Rolling Thunder"*
- **Thời lượng (`Window & ~s`):** 2:35 - 3:12 (~37.6s; ước lượng theo VO + khoảng không lời)
- **Cỡ cảnh & Bố cục:** WS · Khung `4:3` thuần `VF-03` + `VF-05` (`0` side-blur)
- **Nội dung Hình ảnh & Lớp Chữ trên hình:** Montage liên tục `VF-03` (`66-21A`, `mute`) và `VF-05` (`66-27A`, `mute`) cho bối cảnh không quân `1966` · `TEXT: pill ARCHIVAL FILM · 1966 CONTEXT` (`dz=0.0`)
- **Mục đích Thị giác:** `[ORIENTATION]` Mở `SEQ-02` bằng chuyển động tư liệu lịch sử thật
- **Chuyển động Máy & Đồ họa:** T23–T25 trích đoạn 1966 đã xác minh đúng bối cảnh → T26 đường rừng → T27–T29 chân dung/typography chức vụ. Không tráo footage để khẳng định một trận cụ thể. Cắt theo câu và điểm nhìn, không pan/zoom vô cớ; ưu tiên footage thật, cut có ý nghĩa.
- **Tư liệu Nguồn & Phân loại (`T1`–`T6`):** `[Asset có sẵn: assets/clips/VF-03_staff-film-report-66-21a-dimoc-26972_excerpt.mp4 (mute) + VF-05 (mute)]` `[T2-ILLUSTRATIVE]`
- **Ánh sáng, Bảng màu & Cue Âm thanh:** Film grain dịu · BGM-25 biến thể neutral/low pulse; không BGM-24 hóm hỉnh trên cảnh chiến tranh. SFX-28 nhẹ chỉ trên cut giấy/timeline nếu có hình minh họa giấy, không trên footage.
- **Chuyển cảnh & Kiểm tra Safe Zone:** Hard Cut · Không đè nhãn lên mặt người

### `S07`
- **Khớp Beat & Cụm từ neo:** B04 (`T30–T43`) · *"That January, Harvard law professor Roger Fisher came up with a strikingly literal an"*
- **Thời lượng (`Window & ~s`):** 3:12 - 4:32 (~79.8s; ước lượng theo VO + khoảng không lời)
- **Cỡ cảnh & Bố cục:** MS · Trục thời gian mảnh `T4` trên nền `VF-03`/`VF-05` mờ tối `35%`
- **Nội dung Hình ảnh & Lớp Chữ trên hình:** Dòng thời gian **`Jan 1966 · Roger Fisher → Summer 1966 · JASON Study`** trên nền footage `1966` (`mute`; đã tránh `VF-06`/`VF-07` lệch `BMEWS`/`NATO 1963`) · `TEXT: 3 mốc ngắn` (`dz=0.0`)
- **Mục đích Thị giác:** `[ORIENTATION]` Giúp khán giả mới theo kịp xuất xứ ý tưởng khoa học gia
- **Chuyển động Máy & Đồ họa:** T30–T34 dòng thời gian/khái niệm barrier, T35–T37 trang tên nhóm nghiên cứu, T38–T40 từng kết luận, T41–T43 dấu hỏi thông tin. Không dùng một khung timeline suốt cảnh. Cắt theo câu và điểm nhìn, không pan/zoom vô cớ; ưu tiên footage thật, cut có ý nghĩa.
- **Tư liệu Nguồn & Phân loại (`T1`–`T6`):** `[Asset có sẵn: VF-03 (mute) + VF-05 (mute)]` `[T4-EXPLANATORY]`
- **Ánh sáng, Bảng màu & Cue Âm thanh:** Cool neutral + Bronze · BGM-25 neutral analytical, đổi texture tại T35; rút sau T38. TBD-Focus-air hoặc không, một airy transition khi đổi kết luận, không lặp. **Khoảng không lời:** `SIL-06` sau T38 3s — Dừng ở hai kết luận, chỉ hiện tóm tắt đã kiểm nguồn, không chạy thêm chữ.
- **Chuyển cảnh & Kiểm tra Safe Zone:** Crossfade `0.45 s` · Safe Zone sạch

### `S08`
- **Khớp Beat & Cụm từ neo:** B05 (`T44–T54`) · *"In September nineteen sixty-six, Lieutenant General Alfred Starbird took charge under"*
- **Thời lượng (`Window & ~s`):** 4:32 - 5:42 (~69.7s; ước lượng theo VO + khoảng không lời)
- **Cỡ cảnh & Bố cục:** WS · Chồng chữ thoáng → Bản đồ **Natural Earth `3`-stage** (`#0E151E`/`#D2A354`)
- **Nội dung Hình ảnh & Lớp Chữ trên hình:** Mật danh xuất hiện theo cụm; bản đồ vùng Việt Nam/Lào định vị khái quát, không đánh dấu vị trí triển khai. Giữ tên hàng rào điện tử McNamara, giải nghĩa network ≠ wall.
- **Mục đích Thị giác:** `[METAPHOR]` Khai thác hài công sở `T51–T52` và xóa ngộ nhận về chữ *"fence"*
- **Chuyển động Máy & Đồ họa:** T44–T47 ngày tháng theo 2 cut; T48–T51 tên gọi xuất hiện theo cụm, không tick từng chữ; T52–T54 bản đồ định vị vùng chung, không vẽ vị trí thiết bị. Giữ chữ Việt chính xác. Cắt theo câu và điểm nhìn, không pan/zoom vô cớ; ưu tiên footage thật, cut có ý nghĩa.
- **Tư liệu Nguồn & Phân loại (`T1`–`T6`):** `[Asset Spec mới: Natural Earth Map DMZ vs Laos | FALLBACK: nền mờ VF-05 (mute)]` `[T4-EXPLANATORY]`
- **Ánh sáng, Bảng màu & Cue Âm thanh:** Natural Earth `#0E151E` / `#D2A354` · BGM-24 dry wit chỉ T48–T52, trước đó dùng BGM-25 neutral; hạ nhạc ở punchline. SFX-28 một tiếng giấy trên typography bàn giấy nếu có chuyển động giấy; mặc định không SFX punchline, không tick liên tục. **Khoảng không lời:** `SIL-07` sau T51 0.8s — Giữ typography mật danh như đống việc bàn giấy; không meme chèn.
- **Chuyển cảnh & Kiểm tra Safe Zone:** Hard Cut · Kiểm `D-147` nếu bản đồ rộng tới Biển Đông

### `S09`
- **Khớp Beat & Cụm từ neo:** B06 (`T55–T60`) · *"So what does an electronic fence actually have to do with a forest?"*
- **Thời lượng (`Window & ~s`):** 5:42 - 6:13 (~31.7s; ước lượng theo VO + khoảng không lời)
- **Cỡ cảnh & Bố cục:** CU bóng rèm → WS cửa sổ, dark cinematic, full-width.
- **Nội dung Hình ảnh & Lớp Chữ trên hình:** Plate minh họa cửa sổ phòng ngủ đêm với rèm/bóng cây, không người, không chữ giải thích. Tên asset tạm ILL-NIGHT-WINDOW, gen ảnh AI minh họa nếu thiếu, không gắn nhãn tư liệu. T60 cut trở lại hiện vật.
- **Mục đích Thị giác:** `[METAPHOR]` Phân biệt *"phát hiện tiếng động"* và *"hiểu ý nghĩa của nó"*
- **Chuyển động Máy & Đồ họa:** T55–T57 tạo plate minh họa cửa sổ phòng ngủ (ngữ cảnh hiện đại, không tư liệu); T58–T59 cùng hình + thay góc nhìn qua cut, T60 trở lại đài/hiện vật. Không dùng ảnh CIA làm ví dụ phòng ngủ. Cắt theo câu và điểm nhìn, không pan/zoom vô cớ; ưu tiên footage thật, cut có ý nghĩa.
- **Tư liệu Nguồn & Phân loại (`T1`–`T6`):** [Asset Spec mới: ILL-NIGHT-WINDOW — editorial illustration/AI nếu cần; không tư liệu] [T4-EXPLANATORY] · chờ duyệt hình theo schema thực tế, nếu không có dùng graphic abstract không nhận là ảnh lịch sử.
- **Ánh sáng, Bảng màu & Cue Âm thanh:** Deep Obsidian · BGM-23 sparse mystery, tắt hoàn toàn T56–SIL-09; chỉ trở lại T60. TBD-Night-window (1–2s trong hold 5s) chỉ trên plate hiện đại minh họa sau T57; không tiếng giả chiến trường, không giải đáp nguồn tiếng. **Khoảng không lời:** `SIL-08` sau T57 5s — Minh họa cửa sổ phòng ngủ đêm, bóng cây chuyển nhẹ; người xem tự đoán tiếng gì; `SIL-09` sau T59 1.5s — Giữ cửa sổ thêm một nhịp, không chữ giải thích punchline.
- **Chuyển cảnh & Kiểm tra Safe Zone:** Crossfade `0.5 s` · Safe Zone sạch

### `S10`
- **Khớp Beat & Cụm từ neo:** B06 (`T61–T73`) · *"The project's devices included sensors for sound and vibration, one of which was call"*
- **Thời lượng (`Window & ~s`):** 6:13 - 7:20 (~67.2s; ước lượng theo VO + khoảng không lời)
- **Cỡ cảnh & Bố cục:** MS → CU · `VA-03` giữ nguyên khung ngang (`contain`), cắt sang `VA-04`
- **Nội dung Hình ảnh & Lớp Chữ trên hình:** `OP-2E` thả cảm biến địa chấn (`VA-03`), nối ống nạp cảm biến (`VA-04`), hiện chữ **`Cây nhiệt đới · "Tropical Tree"`** (`T65`) · `TEXT: pill ARCHIVAL PHOTO · U.S. Navy / USAF (PD)` (`dz=0.0`)
- **Mục đích Thị giác:** `[PROOF]` Cho khán giả thấy hiện vật thật ngay khi giải thích biệt danh VN
- **Chuyển động Máy & Đồ họa:** T61–T65 hiện vật từ toàn → cận hình dáng, T66–T69 đổi ảnh/nhãn khái niệm, T70–T73 về bối cảnh trung tính; không sơ đồ cấu tạo hoặc triển khai. Cắt theo câu và điểm nhìn, không pan/zoom vô cớ; ưu tiên footage thật, cut có ý nghĩa.
- **Tư liệu Nguồn & Phân loại (`T1`–`T6`):** `[Asset có sẵn: VA-03 + VA-04]` `[T1-ARCHIVE]`
- **Ánh sáng, Bảng màu & Cue Âm thanh:** Archival grain · BGM-23 discovery thưa, tắt pulse trước T70; đoạn hậu quả dùng BGM-09 tối giản hoặc im. TBD-Focus-air rất nhẹ tại reveal hiện vật T65 nếu cần; không cơ khí kích hoạt/âm chiến sự. **Khoảng không lời:** `SIL-10` sau T65 3s — Cận đặc trưng hình dáng của hiện vật, đối chiếu tên Việt/Anh, tránh sơ đồ kỹ thuật; `SIL-11` trước T70 1.5s — Hạ thông tin đồ họa, chuyển sang cảnh bối cảnh trung tính.
- **Chuyển cảnh & Kiểm tra Safe Zone:** Hard Cut · Không cắt mất cánh `OP-2E`

### `S11`
- **Khớp Beat & Cụm từ neo:** B07 (`T74–T81`) · *"Now let's follow the story away from the forest, to the people dealing with all that "*
- **Thời lượng (`Window & ~s`):** 7:20 - 8:02 (~41.3s; ước lượng theo VO + khoảng không lời)
- **Cỡ cảnh & Bố cục:** WS · `VA-01`/`VA-02`/`VA-21` → Bản đồ **`Natural Earth 3-stage`** (`#0E151E`/`#D2A354`)
- **Nội dung Hình ảnh & Lớp Chữ trên hình:** Ảnh máy bay và phi hành đoàn làm bối cảnh; map định vị địa lý rộng Nakhon Phanom, không sơ đồ Ground→Sky→Brain hoặc đường truyền tác chiến.
- **Mục đích Thị giác:** `[ORIENTATION]` Vẽ rõ toàn cảnh đường truyền tín hiệu từ rừng sang Thái Lan
- **Chuyển động Máy & Đồ họa:** T74–T78 tư liệu máy bay/phi hành đoàn nếu đúng ngữ cảnh; T79–T81 ảnh không gian trung tâm/định vị địa lý chung, không sơ đồ đường truyền hoạt động thực tế. Cắt theo câu và điểm nhìn, không pan/zoom vô cớ; ưu tiên footage thật, cut có ý nghĩa.
- **Tư liệu Nguồn & Phân loại (`T1`–`T6`):** `[Asset có sẵn: VA-01 + VA-02 + VA-21]` `[T1-ARCHIVE]` + `[T4-EXPLANATORY]`
- **Ánh sáng, Bảng màu & Cue Âm thanh:** Cool steel + `#D2A354` · BGM-25 industrial scale, một đoạn khác S06–07, không loop lộ. TBD-Soft-transition một tonal texture trên đồ họa định vị, không tiếng máy bay.
- **Chuyển cảnh & Kiểm tra Safe Zone:** Wipe `0.45 s` · Kiểm `D-147` nếu bản đồ rộng tới Biển Đông

### `S12`
- **Khớp Beat & Cụm từ neo:** B07 (`T82–T88`) · *"And remember, the nineteen sixties had a very different idea of a computer."*
- **Thời lượng (`Window & ~s`):** 8:02 - 8:45 (~43.3s; ước lượng theo VO + khoảng không lời)
- **Cỡ cảnh & Bố cục:** MS → CU · `VA-09`/`VA-17` (`contain`) → `VA-10`/`VA-18`
- **Nội dung Hình ảnh & Lớp Chữ trên hình:** Bảng điều khiển `IBM 360/65` giữ khung tĩnh sắc nét đúng nhịp **punchline giữa câu `T83`** (*"office — and you didn't."*), nối ảnh bên trong tủ máy `VA-18` · `TEXT: pill MUSEUM SPECIMEN · CC BY-SA 4.0 / CC BY 2.0` (`dz=0.0`)
- **Mục đích Thị giác:** `[SCALE]` Giúp khán giả hiện đại cảm nhận quy mô phòng máy `1960s`
- **Chuyển động Máy & Đồ họa:** T82–T83 ảnh phòng máy để hài thị giác; T84–T86 đổi góc rộng/cận tủ máy; T87–T88 biểu diễn dấu hỏi thông tin, không mô phỏng giao diện hoạt động quân sự. Cắt theo câu và điểm nhìn, không pan/zoom vô cớ; ưu tiên footage thật, cut có ý nghĩa.
- **Tư liệu Nguồn & Phân loại (`T1`–`T6`):** `[Asset có sẵn: VA-09 + VA-17 + VA-10 + VA-18]` `[T6-CONTEMPORARY]`
- **Ánh sáng, Bảng màu & Cue Âm thanh:** Cool steel + Bronze · BGM-24 dry wit riêng T82–T83; sang BGM-25 restrained ở T84–T88. SFX-55 hum thiết kế trên plate máy tính có nhãn minh họa, không biểu diễn máy hoạt động đúng lịch sử; tắt gần punchline. **Khoảng không lời:** `SIL-12` sau T83 0.8s — Hold ảnh máy tính chiếm cả phòng; đừng cắt mất punchline.
- **Chuyển cảnh & Kiểm tra Safe Zone:** Hard Cut · Credit `CC` rõ góc dưới

### `S13`
- **Khớp Beat & Cụm từ neo:** B08 (`T89–T95`) · *"In nineteen seventy-one, an Air Force officer compared the network to a pinball machi"*
- **Thời lượng (`Window & ~s`):** 8:45 - 9:28 (~42.4s; ước lượng theo VO + khoảng không lời)
- **Cỡ cảnh & Bố cục:** CU · Cận `VA-09` → cắt thẳng `VA-14` đường rừng
- **Nội dung Hình ảnh & Lớp Chữ trên hình:** Minh họa pinball riêng có nhãn Illustration; tên thiết kế lạ bằng chữ; chuyển sang ảnh con người/đường rừng khi T94, không hình vui trên hậu quả.
- **Mục đích Thị giác:** `[HOOK-CONTRAST]` Bước chuyển tông dứt khoát từ hài công nghệ sang chiến tranh thật
- **Chuyển động Máy & Đồ họa:** T89 ví dụ pinball minh họa riêng (không tái dựng màn hình hệ thống); T90–T93 typography đơn giản, T94–T95 cắt về con người/đường rừng, nghiêm túc. Cắt theo câu và điểm nhìn, không pan/zoom vô cớ; ưu tiên footage thật, cut có ý nghĩa.
- **Tư liệu Nguồn & Phân loại (`T1`–`T6`):** `[Asset có sẵn: VA-09 + VA-14]` `[T6-CONTEMPORARY]` + `[T1-ARCHIVE]`
- **Ánh sáng, Bảng màu & Cue Âm thanh:** Ngắt nhạc `1.0 s` trước `T94` + `SFX-48` trầm · BGM-24 understated trước T93; hard musical stop ở SIL-13, T94–T95 không hài. Không SFX động vật, pinball, cartoon, hoặc impact; dùng im lặng làm điểm chuyển. **Khoảng không lời:** `SIL-13` sau T93 2s — Rời hình minh họa thiết kế lạ, về ảnh con người/bối cảnh trung tính.
- **Chuyển cảnh & Kiểm tra Safe Zone:** Dip `0.45 s` · Safe Zone sạch

### `S14`
- **Khớp Beat & Cụm từ neo:** B09 (`T96–T100`) · *"The summer of nineteen sixty-seven saw work begin on the physical barrier."*
- **Thời lượng (`Window & ~s`):** 9:28 - 9:55 (~27.6s; ước lượng theo VO + khoảng không lời)
- **Cỡ cảnh & Bố cục:** WS · Khung `4:3` thuần `VF-01` (`mute`, `0` side-blur, `NO-HUMOR ZONE`)
- **Nội dung Hình ảnh & Lớp Chữ trên hình:** Giới thiệu căn cứ `Khe Sanh` & thả cảm biến `VA-05` (`Operation Niagara`) · `TEXT: dateline "1967–1968 · Khe Sanh / DMZ"` (`dz=0.0`)
- **Mục đích Thị giác:** `[ORIENTATION]` Thiết lập bối cảnh trước khi phát lời chứng gốc `S15`
- **Chuyển động Máy & Đồ họa:** T96–T98 ảnh bối cảnh công trình và tên nơi; T99–T100 đổi sang footage bối cảnh có xác nhận; không minh họa chi tiết bố trí quân sự. Cắt theo câu và điểm nhìn, không pan/zoom vô cớ; ưu tiên footage thật, cut có ý nghĩa.
- **Tư liệu Nguồn & Phân loại (`T1`–`T6`):** `[Asset có sẵn: VF-01 (mute) + VA-05]` `[T1-ARCHIVE]`
- **Ánh sáng, Bảng màu & Cue Âm thanh:** Desaturated · BGM-09 restrained, không trống chiến tranh, rút ra trước S15. Không SFX, footage mute, không room tone giả hiện trường.
- **Chuyển cảnh & Kiểm tra Safe Zone:** Hard Cut · Tuân thủ `[BAN-01]`

### `S15`
- **Khớp Beat & Cụm từ neo:** B09 · **`VF-01` ARCHIVAL AUDIO INSERT (VO=N/A; excerpt bối cảnh kiểm lại)**
- **Thời lượng (`Window & ~s`):** 9:55 - 10:07 (~12.0s; ước lượng theo VO + khoảng không lời)
- **Cỡ cảnh & Bố cục:** MS · Cửa sổ `4:3` `VF-01` nổi bật trên nền `#0E1217` (`NO-HUMOR ZONE`)
- **Nội dung Hình ảnh & Lớp Chữ trên hình:** Giữ 8–12s lời gốc bối cảnh chung trong VF-01 nếu xác minh transcript, quyền và In/Out; không trích nội dung chỉ dẫn/bố trí quân sự. Nhãn Archival Audio · U.S. DoD DIMOC + phụ đề đúng transcript. Fallback 12s tư liệu câm, không VO.
- **Mục đích Thị giác:** [BREATH] Để tư liệu tự lên tiếng nếu phù hợp; fallback tư liệu câm với khoảng lắng.
- **Chuyển động Máy & Đồ họa:** Một đoạn tiếng gốc 8–12s nói bối cảnh lịch sử đã đối chiếu; nếu không có trích đoạn phù hợp phi thao tác, giữ 12s tư liệu câm đã xác minh và khoảng gần im, không VO thay thế. Cắt theo câu và điểm nhìn, không pan/zoom vô cớ; ưu tiên footage thật, cut có ý nghĩa.
- **Tư liệu Nguồn & Phân loại (`T1`–`T6`):** `[Asset có sẵn: VF-01 (AUDIO ON · -6 dB + limiter)]` `[T1-ARCHIVE]`
- **Ánh sáng, Bảng màu & Cue Âm thanh:** Obsidian · archival contrast · BGM OFF trong toàn insert; không chèn SFX, chỉ tiếng gốc có xác minh hoặc bản mute fallback. Không SFX, không BGM. VF-01 tiếng gốc độc lập, kiểm nguồn và phụ đề; gain theo tai/meter, không đóng đinh -6 dB.
- **Chuyển cảnh & Kiểm tra Safe Zone:** Crossfade audio `0.3 s` · Phụ đề rõ, không che nhãn nguồn

### `S16`
- **Khớp Beat & Cụm từ neo:** B09 (`T101–T113`) · *"The physical wall along the D-M-Z, for all that planning, never got finished."*
- **Thời lượng (`Window & ~s`):** 10:07 - 11:19 (~71.8s; ước lượng theo VO + khoảng không lời)
- **Cỡ cảnh & Bố cục:** MCU · Chân dung `VA-24` (`3000×2002`) lệch trái
- **Nội dung Hình ảnh & Lớp Chữ trên hình:** Bộ trưởng Quốc phòng `Melvin Laird` (`VA-24`, `PD-USGov`) đánh dấu thời điểm đình chỉ bức tường vật lý tháng `3/1969` · `TEXT: dateline "March 1969 · DMZ Barrier Shelved"` (`dz=0.0`)
- **Mục đích Thị giác:** `[PROOF]` Chốt mốc chuyển giao lãnh đạo Lầu Năm Góc
- **Chuyển động Máy & Đồ họa:** T101–T104 ảnh người/mốc quyết định; T105–T107 tách chữ barrier và surveillance; T108–T113 bối cảnh thay đổi qua ảnh mới. Không giữ ảnh Laird cho mọi câu. Cắt theo câu và điểm nhìn, không pan/zoom vô cớ; ưu tiên footage thật, cut có ý nghĩa.
- **Tư liệu Nguồn & Phân loại (`T1`–`T6`):** `[Asset có sẵn: assets/images/VA-24_melvin-laird.jpg]` `[T1-ARCHIVE]`
- **Ánh sáng, Bảng màu & Cue Âm thanh:** Archival bronze · BGM-09 neutral, giữ nốt T105–T106, tan ở SIL-15; không nhạc dâng vào chiến tranh. Không hit. optional SFX-25 nối VO nếu cần. **Khoảng không lời:** `SIL-14` sau T106 1.5s — Mốc dừng hàng rào vật lý biến mất, còn dòng chữ Electronic surveillance continued; `SIL-15` sau T113 3s — Máy tính/ảnh tư liệu chuyển bằng match cut sang đường núi (không lộ địa điểm tác chiến chi tiết).
- **Chuyển cảnh & Kiểm tra Safe Zone:** Dip `0.5 s` · Safe Zone sạch

### `S17`
- **Khớp Beat & Cụm từ neo:** B10–B11 (`T114–T128`) · *"Let's switch perspectives for a moment."*
- **Thời lượng (`Window & ~s`):** 11:19 - 12:50 (~90.8s; ước lượng theo VO + khoảng không lời)
- **Cỡ cảnh & Bố cục:** WS → MS · Phối ảnh ngang `CC0` (`VA-06`) & dọc `contain` (`VA-15`, `VA-22`)
- **Nội dung Hình ảnh & Lớp Chữ trên hình:** Chuyển hẳn sang không gian **Trường Sơn**: xe đạp thồ (`VA-06`, `CC0`), hiện vật bảo tàng (`VA-16`, `CC BY-SA 4.0`), `VA-15`, `VA-22` xen `VF-04` (`mute` bắt buộc) · `TEXT: "Ho Chi Minh Trail · Trường Sơn"` (`dz=0.0`)
- **Mục đích Thị giác:** `[ORIENTATION]` Kết nối tên gọi quốc tế với ký ức con người Việt Nam
- **Chuyển động Máy & Đồ họa:** T114–T119 mở rộng cảnh quan, định vị Trường Sơn và xe đạp; T120–T122 đổi từ phong cảnh sang dấu vết đời sống; T123–T128 hình người/đường lao động đã đúng bối cảnh. Không lặp một ảnh VA-08. Cắt theo câu và điểm nhìn, không pan/zoom vô cớ; ưu tiên footage thật, cut có ý nghĩa.
- **Tư liệu Nguồn & Phân loại (`T1`–`T6`):** `[Asset có sẵn: VA-06 + VA-15 + VA-16 + VA-22 + VF-04 (mute BẮT BUỘC)]` `[T6-CONTEMPORARY]` + `[T1-ARCHIVE]`
- **Ánh sáng, Bảng màu & Cue Âm thanh:** Forest muted · BGM-23 phiên bản nhân văn/ấm và thưa, hoặc cue mới C nếu audition chưa đạt; bỏ BGM ở SIL-16. SFX-53 ambience rừng chỉ trên plate minh họa riêng có ghi rõ Designed ambience; không gắn lên footage câm. SIL-16 để ambience kể. **Khoảng không lời:** `SIL-16` sau T119 7s — Ảnh đường rừng rộng → xe đạp thồ VA-06; để nhìn đồ vật & con người.
- **Chuyển cảnh & Kiểm tra Safe Zone:** Crossfade `0.5 s` · Credit `CC BY-SA 4.0` cho `VA-16`

### `S18`
- **Khớp Beat & Cụm từ neo:** B11 (`T129–T140`) · *"It is easy to forget, when looking at the machinery, who actually bore the consequenc"*
- **Thời lượng (`Window & ~s`):** 12:50 - 13:49 (~59.3s; ước lượng theo VO + khoảng không lời)
- **Cỡ cảnh & Bố cục:** WS · Khung `4:3` `VF-04` (`mute` bắt buộc, `0` side-blur, `NO-HUMOR ZONE`)
- **Nội dung Hình ảnh & Lớp Chữ trên hình:** `VF-04` (`mute` bắt buộc) xen `VA-07` và `VA-03` (`OP-2E` thả cảm biến) · `TEXT: NONE`
- **Mục đích Thị giác:** `[BREATH]` Khoảng lắng cho khán giả cảm nhận điều kiện thực địa
- **Chuyển động Máy & Đồ họa:** T129–T136 tư liệu bối cảnh trung tính, không cảnh thương tích; T137–T140 máy tính/đường rừng nối bằng cut. Khoảng tĩnh không hiệu ứng gây sốc. Cắt theo câu và điểm nhìn, không pan/zoom vô cớ; ưu tiên footage thật, cut có ý nghĩa.
- **Tư liệu Nguồn & Phân loại (`T1`–`T6`):** `[Asset có sẵn: VF-04 (mute BẮT BUỘC) + VA-07 + VA-03]` `[T1-ARCHIVE]`
- **Ánh sáng, Bảng màu & Cue Âm thanh:** Low-key · BGM-09 rất thưa, hoàn toàn off tại SIL-17/SIL-18; không piano buồn thao túng cảm xúc. SIL-17/SIL-18 gần im, không nhạc và sound giả chiến tranh. Nếu dùng SFX-53/42 ngoài hold chỉ trên plate minh họa, không trên tư liệu. **Khoảng không lời:** `SIL-17` sau T132 4s — Ảnh bối cảnh không bạo lực, không chữ thương vong hoặc khuôn mặt không rõ danh tính; tĩnh; `SIL-18` sau T138 2.5s — Máy tính và đường rừng xuất hiện kế tiếp, không so đọ điểm số.
- **Chuyển cảnh & Kiểm tra Safe Zone:** Crossfade `0.5 s` · Safe Zone sạch

### `S19`
- **Khớp Beat & Cụm từ neo:** B12 (`T141–T154`) · *"Remember our mysterious noise outside the bedroom?"*
- **Thời lượng (`Window & ~s`):** 13:49 - 15:11 (~82.3s; ước lượng theo VO + khoảng không lời)
- **Cỡ cảnh & Bố cục:** MS · Tư liệu đường rừng thật (`NO-HUMOR ZONE`, `0` chân dung AI)
- **Nội dung Hình ảnh & Lớp Chữ trên hình:** `VA-14` & `VA-08` kèm nhãn gọn **`Nguyễn Bá Tòng · Engineer (Lạng Sơn)`** (`dz=0.0`) · `TEXT: Callout tên & quê quán`
- **Mục đích Thị giác:** `[PROOF]` Giới thiệu con người phía sau hồi ức chiếc radio một cách tôn trọng
- **Chuyển động Máy & Đồ họa:** T141–T143 callback ví dụ ngoài phòng ngủ; T144–T148 tên và tiểu sử Tòng trên ảnh bối cảnh; T149–T154 ảnh hiện vật từ xa và đường rừng. Không gán danh tính nếu chưa xác minh. Cắt theo câu và điểm nhìn, không pan/zoom vô cớ; ưu tiên footage thật, cut có ý nghĩa.
- **Tư liệu Nguồn & Phân loại (`T1`–`T6`):** `[Asset có sẵn: VA-14 + VA-08]` `[T1-ARCHIVE]`
- **Ánh sáng, Bảng màu & Cue Âm thanh:** Warm muted · BGM-23 phiên bản nhân văn không vui, hoặc C; rút khi nhắc hiểm nguy. Không thiết kế âm bom/mìn; optional nền nhạc đơn độc, không giả tiếng địa điểm. **Khoảng không lời:** `SIL-19` sau T144 2.5s — Tên Nguyễn Bá Tòng trên nền đường rừng bối cảnh, không dùng ảnh người khác như chân dung ông; `SIL-20` sau T154 3s — Giữ bối cảnh rừng tối rồi chuyển sang hiện vật bảo tàng (nhãn minh họa).
- **Chuyển cảnh & Kiểm tra Safe Zone:** Crossfade `0.5 s` · Safe Zone sạch

### `S20`
- **Khớp Beat & Cụm từ neo:** B13 (`T155–T173`) · *"Now that we've met Tòng, look again at those strange objects his account describes."*
- **Thời lượng (`Window & ~s`):** 15:11 - 16:25 (~73.8s; ước lượng theo VO + khoảng không lời)
- **Cỡ cảnh & Bố cục:** MS · Xen kẽ `VA-04`, `VA-13`, `VF-05` (`mute`)
- **Nội dung Hình ảnh & Lớp Chữ trên hình:** Mô tả ở mức **khái quát lịch sử** — **cấm** mọi sơ đồ hướng dẫn tháo lắp hay thao tác vũ khí (`[BAN-06]`) · `TEXT: pill ARCHIVAL PHOTO` (`dz=0.0`)
- **Mục đích Thị giác:** `[ORIENTATION]` Giữ mạch khám phá khoa học an toàn phi thao tác
- **Chuyển động Máy & Đồ họa:** T155–T159 nhãn bảo tàng → bối cảnh không nhãn; T160–T164 ảnh hiện vật và typography tên; T165–T173 trở lại khái niệm đọc tín hiệu, không chi tiết cơ chế hay quy trình. Cắt theo câu và điểm nhìn, không pan/zoom vô cớ; ưu tiên footage thật, cut có ý nghĩa.
- **Tư liệu Nguồn & Phân loại (`T1`–`T6`):** `[Asset có sẵn: VA-04 + VA-13 + VF-05 (mute)]` `[T1-ARCHIVE]`
- **Ánh sáng, Bảng màu & Cue Âm thanh:** Vintage neutral · BGM-23 sparse discovery, motif A quay lại rất nhỏ cuối cảnh; không nhạc căng thriller. SFX-28 optional nếu có nhãn giấy minh họa chuyển động thật; không âm thao tác. **Khoảng không lời:** `SIL-21` sau T159 2s — Match cut nhãn bảo tàng sang ảnh bối cảnh không nhãn; để mắt thấy sự khác biệt; `SIL-22` sau T173 2.5s — Khép đồ vật, một khung tối mở sang chiếc radio S21.
- **Chuyển cảnh & Kiểm tra Safe Zone:** Hard Cut · Không zoom vào chữ hướng dẫn trên hiện vật

### `S21`
- **Khớp Beat & Cụm từ neo:** B14 (`T174–T189`) · *"And finally, we can bring back that little radio."*
- **Thời lượng (`Window & ~s`):** 16:25 - 17:49 (~83.8s; ước lượng theo VO + khoảng không lời)
- **Cỡ cảnh & Bố cục:** CU → MS · **Signature Callback** từ `S01` / `S03`
- **Nội dung Hình ảnh & Lớp Chữ trên hình:** VA-19/VA-20 chỉ là radio minh họa, không gắn danh tính đài thật. T4 ghi Vietnamese recollection, không tái hiện cách đánh lừa hoặc minh họa mối liên hệ thao tác–hậu quả. Bối cảnh không bạo lực, không tự nhận là đúng địa điểm/tấn công.
- **Mục đích Thị giác:** `[PROOF]` Trả lời vòng câu hỏi mở đầu bằng callback hình ảnh đắt giá
- **Chuyển động Máy & Đồ họa:** T174–T179 radio minh họa tách riêng ảnh bối cảnh; T180–T182 máy tính/nhận xét thông tin, T183–T189 đường rừng. Không mô phỏng việc gây nhiễu, đồng bộ radio với hậu quả hoặc làm sơ đồ thao tác. Cắt theo câu và điểm nhìn, không pan/zoom vô cớ; ưu tiên footage thật, cut có ý nghĩa.
- **Tư liệu Nguồn & Phân loại (`T1`–`T6`):** `[Asset có sẵn: VA-19 + VA-20 + VF-03 (mute)]` `[T2-ILLUSTRATIVE]` + `[T4-EXPLANATORY]`
- **Ánh sáng, Bảng màu & Cue Âm thanh:** Bronze spotlight · BGM-23 A reprise trung tính T174–T179; T180–T189 BGM-09 restraint hoặc im, tuyệt đối không BGM-24. Không dùng SFX-54 tuning hay SFX-56 máy phát tại callback lịch sử; chỉ motif nhạc, ngắt ở SIL-24. Không tạo chuỗi thao tác. **Khoảng không lời:** `SIL-23` sau T179 3s — Radio minh họa đặt cạnh ảnh máy tính bằng hai cut, không sơ đồ liên kết hoặc tái hiện cách làm; `SIL-24` sau T188 4s — Tư liệu bối cảnh đường rừng không bạo lực; không mô phỏng vụ tấn công.
- **Chuyển cảnh & Kiểm tra Safe Zone:** Hard Cut · Credit `CC BY-SA 2.0` gọn góc dưới

### `S22`
- **Khớp Beat & Cụm từ neo:** B14 (`T190–T197`) · *"That's the story the veterans left behind."*
- **Thời lượng (`Window & ~s`):** 17:49 - 18:35 (~46.5s; ước lượng theo VO + khoảng không lời)
- **Cỡ cảnh & Bố cục:** WS · Chữ typography đồng sạch trên nền tối `VA-07`
- **Nội dung Hình ảnh & Lớp Chữ trên hình:** T190–T196 ảnh bối cảnh và nhận xét “One recollection ≠ whole project”; T197 mới hiện “gậy ông đập lưng ông” cùng nghĩa ngắn tiếng Anh, không hình hài bạo lực.
- **Mục đích Thị giác:** `[METAPHOR]` Cầu nối văn hóa Việt Nam dành cho khán giả quốc tế
- **Chuyển động Máy & Đồ họa:** T190–T196 dùng ảnh và dòng “One recollection ≠ whole project” (nhận xét biên tập); T197 mới hiện thành ngữ cùng nghĩa Anh. Không giữ typography 30–50s. Cắt theo câu và điểm nhìn, không pan/zoom vô cớ; ưu tiên footage thật, cut có ý nghĩa.
- **Tư liệu Nguồn & Phân loại (`T1`–`T6`):** `[Asset có sẵn: assets/images/VA-07_ho-chi-minh-trail-002.jpg]` `[T1-ARCHIVE]`
- **Ánh sáng, Bảng màu & Cue Âm thanh:** Dark calm · BGM-09 hoặc BGM-22 sparse reflective, không nhạc hài, để câu thành ngữ tự lắng. Không Foley minh họa nghĩa đen; nhạc/im lặng kể. **Khoảng không lời:** `SIL-25` sau T197 4s — Thành ngữ Việt rồi dòng paraphrase Anh ngắn; giữ cho người xem tự suy ngẫm.
- **Chuyển cảnh & Kiểm tra Safe Zone:** Crossfade `0.5 s` · Kiểm chuẩn dấu Unicode

### `S23`
- **Khớp Beat & Cụm từ neo:** B15 (`T198–T216`) · *"This wasn't the only episode of misleading information described in Vietnamese accoun"*
- **Thời lượng (`Window & ~s`):** 18:35 - 20:16 (~100.6s; ước lượng theo VO + khoảng không lời)
- **Cỡ cảnh & Bố cục:** Hai khung nối tiếp đối chiếu điểm đứng, không viền (NO-HUMOR ZONE)
- **Nội dung Hình ảnh & Lớp Chữ trên hình:** Nửa đầu: `VF-01` (`mute`) + `VA-15` + `VA-22`; đoạn kết `B15`: **song song `VA-09` (`IBM 360/65`) vs. `VA-06` (xe đạp thồ Trường Sơn)** · `TEXT: "Two Vantage Points"` (`dz=0.0`)
- **Mục đích Thị giác:** `[BREATH]` Dừng quan sát hai góc nhìn đối chiếu nhau công tâm
- **Chuyển động Máy & Đồ họa:** T198–T207 đường rừng & vật dụng lao động, T208–T213 đối chiếu loại nguồn bằng hai khung, T214–T216 hai thế giới đối nhau qua nối hình; không nhạc hài trên hậu quả. Cắt theo câu và điểm nhìn, không pan/zoom vô cớ; ưu tiên footage thật, cut có ý nghĩa.
- **Tư liệu Nguồn & Phân loại (`T1`–`T6`):** `[Asset có sẵn: VF-01 (mute) + VA-15 + VA-22 + VA-09 + VA-06]` `[T1-ARCHIVE]` + `[T6-CONTEMPORARY]`
- **Ánh sáng, Bảng màu & Cue Âm thanh:** Balanced Obsidian · BGM-09 restraint; nửa đối chiếu nguồn trung tính; chỉ đổi BGM-10 sau S23. Không SFX trên tư liệu; có thể một texture gió trừu tượng trên plate riêng, không giả tiếng suối lịch sử. **Khoảng không lời:** `SIL-26` sau T207 3s — Đường rừng và hiện vật lao động; không dùng ảnh hiện đại như bằng chứng ngày cụ thể; `SIL-27` sau T216 6s — Hai thế giới nhìn nối tiếp, không viền vàng, không tranh thắng thua.
- **Chuyển cảnh & Kiểm tra Safe Zone:** Crossfade `0.6 s` · Credit `CC BY-SA 4.0` cho `VA-09`

### `S24`
- **Khớp Beat & Cụm từ neo:** B16 (`T217–T234`) · *"All right, let's look at how the project's results appeared on paper."*
- **Thời lượng (`Window & ~s`):** 20:16 - 21:57 (~100.6s; ước lượng theo VO + khoảng không lời)
- **Cỡ cảnh & Bố cục:** WS · Biểu đồ đối chiếu lớn thoáng (`BP-03`), không đóng khung hộp nặng
- **Nội dung Hình ảnh & Lớp Chữ trên hình:** Ví dụ spreadsheet công sở giả định trước; sau đó hiển thị số liệu báo cáo chỉ khi đã kiểm nguồn/phạm vi và chú thích estimates. Đánh giá của Senate và CIA/DIA đặt riêng, không gọt % nối tiếp hay suy thành số thật. Nếu thiếu nguồn, dùng sơ đồ định tính.
- **Mục đích Thị giác:** `[SCALE]` Trực quan hóa khoảng cách giữa báo cáo đẹp và đánh giá độc lập
- **Chuyển động Máy & Đồ họa:** T217–T220 ví dụ văn phòng giả định có nhãn editorial illustration; T221–T226 biểu đồ số có nguồn, T227–T230 đối chiếu riêng các ước tính (không trừ nối tiếp), T231–T234 trở lại câu hỏi dữ liệu. Cắt theo câu và điểm nhìn, không pan/zoom vô cớ; ưu tiên footage thật, cut có ý nghĩa.
- **Tư liệu Nguồn & Phân loại (`T1`–`T6`):** `[Asset có sẵn: VA-17 + T4 Chart]` `[T4-EXPLANATORY]` + `[T6-CONTEMPORARY]`
- **Ánh sáng, Bảng màu & Cue Âm thanh:** Clean analytical · BGM-10 dry office cue, nghỉ ở payoff, trở về neutral analytic T221 trở đi, không tiếng thắng lợi. SFX-04 optional một tick cho đồ họa nguồn đã kiểm; không nhiều tick, không tiếng cười. **Khoảng không lời:** `SIL-28` sau T220 1s — Hold spreadsheet giả định, một ô dấu hỏi; không số liệu lịch sử bịa; `SIL-29` sau T230 3s — Giữ đồ họa phân biệt ước tính và đánh giá lại; không báo số chưa kiểm.
- **Chuyển cảnh & Kiểm tra Safe Zone:** Hard Cut · Chữ đọc rõ trên điện thoại

### `S25`
- **Khớp Beat & Cụm từ neo:** B17 (`T235–T245`) · *"Meanwhile, from the Vietnamese side of this story, something else was happening to th"*
- **Thời lượng (`Window & ~s`):** 21:57 - 23:00 (~63.7s; ước lượng theo VO + khoảng không lời)
- **Cỡ cảnh & Bố cục:** WS · Montage nhịp vừa kết hợp ảnh ngang/dọc sạch
- **Nội dung Hình ảnh & Lớp Chữ trên hình:** Đan xen `VA-07`, `VA-08`, `VA-14`, `VA-15`, `VA-22` và `VF-04` (`mute` bắt buộc) · `TEXT: NONE`
- **Mục đích Thị giác:** `[SCALE]` Phản đề thị giác trực tiếp cho biểu đồ ở `S24`
- **Chuyển động Máy & Đồ họa:** T235–T239 hình đường và con người qua 3–4 cut, T240–T245 ảnh tư liệu và lời kể, đừng làm montage chiến thắng. Cắt theo câu và điểm nhìn, không pan/zoom vô cớ; ưu tiên footage thật, cut có ý nghĩa.
- **Tư liệu Nguồn & Phân loại (`T1`–`T6`):** `[Asset có sẵn: VA-07 + VA-08 + VA-14 + VA-15 + VA-22 + VF-04 (mute BẮT BUỘC)]` `[T1-ARCHIVE]`
- **Ánh sáng, Bảng màu & Cue Âm thanh:** Neutral film · BGM-22 biến thể reflective, không nhạc khải hoàn; nếu cue quá bi tráng dùng C. Không SFX, nhạc và montage đủ. **Khoảng không lời:** `SIL-30` sau T239 3s — Montage dừng ở xe đạp/đường rừng, chú trọng con người.
- **Chuyển cảnh & Kiểm tra Safe Zone:** Hard Cut · Safe Zone sạch

### `S26`
- **Khớp Beat & Cụm từ neo:** B18 (`T246–T254`) · *"In March nineteen seventy-two, the last phase of Commando Hunt wrapped up"*
- **Thời lượng (`Window & ~s`):** 23:00 - 24:03 (~63.2s; ước lượng theo VO + khoảng không lời)
- **Cỡ cảnh & Bố cục:** MCU → WS · Tủ máy `IBM 360` hạ sáng dần
- **Nội dung Hình ảnh & Lớp Chữ trên hình:** `VA-10` & `VA-18` tối dần về khung `VF-03` (`mute`) đánh dấu khép lại dự án năm `1973` · `TEXT: dateline "1973"` (`dz=0.0`)
- **Mục đích Thị giác:** `[BREATH]` Khép lại tham vọng công nghệ khổng lồ
- **Chuyển động Máy & Đồ họa:** T246–T250 thay mốc theo câu, T251–T254 tủ máy → đường rừng; không dim một tấm suốt cảnh. Cắt theo câu và điểm nhìn, không pan/zoom vô cớ; ưu tiên footage thật, cut có ý nghĩa.
- **Tư liệu Nguồn & Phân loại (`T1`–`T6`):** `[Asset có sẵn: VA-10 + VA-18 + VF-03 (mute)]` `[T6-CONTEMPORARY]` + `[T1-ARCHIVE]`
- **Ánh sáng, Bảng màu & Cue Âm thanh:** Dim Obsidian · BGM-25 sparse reprise (máy tính) → BGM-22 reflective, dừng ở SIL-31. SFX-55 hum trên plate minh họa máy tính nếu thật sự giúp chuyển, fade theo nhạc; bỏ SFX-05 đóng dự án. **Khoảng không lời:** `SIL-31` sau T253 3s — Tủ máy tối dần, cắt đường rừng rộng; chưa hiện chữ kết.
- **Chuyển cảnh & Kiểm tra Safe Zone:** Dip `0.6 s` · Safe Zone sạch

### `S27`
- **Khớp Beat & Cụm từ neo:** B19 (`T255–T266`) · *"So here we are again, with our little radio."*
- **Thời lượng (`Window & ~s`):** 24:03 - 25:22 (~78.2s; ước lượng theo VO + khoảng không lời)
- **Cỡ cảnh & Bố cục:** WS → MS · Không gian trang trọng (`NO-HUMOR ZONE`)
- **Nội dung Hình ảnh & Lớp Chữ trên hình:** Ảnh phòng máy và bối cảnh con người; tên/danh hiệu Nguyễn Bá Tòng chỉ hiện sau kiểm nguồn, không dùng ảnh người khác như chân dung. Không dùng footage khác ngày làm bằng chứng cho sự kiện cụ thể.
- **Mục đích Thị giác:** `[BREATH]` Tôn vinh con người bền bỉ phía sau chấm sáng màn hình
- **Chuyển động Máy & Đồ họa:** T255–T261 callback đồ vật và phòng máy, T262–T263 người lao động, T264–T266 tên/danh hiệu trên ảnh bối cảnh xác minh. Dùng nhịp tĩnh đúng chỗ, không giữ một ảnh xuyên cả phút. Cắt theo câu và điểm nhìn, không pan/zoom vô cớ; ưu tiên footage thật, cut có ý nghĩa.
- **Tư liệu Nguồn & Phân loại (`T1`–`T6`):** `[Asset có sẵn: VF-01 (mute) + VA-14 + VA-08]` `[T1-ARCHIVE]`
- **Ánh sáng, Bảng màu & Cue Âm thanh:** Warm muted · BGM-22 trang trọng tiết chế, không sad swell trên danh hiệu hoặc hậu quả. Không hiệu ứng danh hiệu, không shutter, tránh mọi âm gây kịch tính. **Khoảng không lời:** `SIL-32` trước T264 2s — Để mắt nhìn cảnh bối cảnh, rồi mới gọi lại tên người; `SIL-33` sau T266 4s — Hold tên và danh hiệu nếu nguồn xác nhận; không gán nhầm chân dung.
- **Chuyển cảnh & Kiểm tra Safe Zone:** Crossfade `0.6 s` · Safe Zone sạch

### `S28`
- **Khớp Beat & Cụm từ neo:** B20 (`T267–T272`) · *"Today, Vietnamese museums preserve examples of those strange tropical trees."*
- **Thời lượng (`Window & ~s`):** 25:22 - 26:07 (~45.8s; ước lượng theo VO + khoảng không lời)
- **Cỡ cảnh & Bố cục:** MS → CU · Hiện vật bảo tàng nối callback đài bán dẫn
- **Nội dung Hình ảnh & Lớp Chữ trên hình:** `VA-16` (`CC BY-SA 4.0`) nối **callback cuối `VA-11`** (`CC BY-SA 2.0`), khép câu hỏi *"What would you want to check first?"* · `TEXT: credit CC rõ góc dưới` (`dz=0.0`)
- **Mục đích Thị giác:** `[METAPHOR]` Đóng vòng tròn trọn vẹn từ `S01` → hiện vật → câu hỏi đời sống
- **Chuyển động Máy & Đồ họa:** T267–T270 bảo tàng → radio → callback cửa sổ; T271 câu hỏi; T272 radio trở lại như S01. Sau 4s kết mới card nguồn. Cắt theo câu và điểm nhìn, không pan/zoom vô cớ; ưu tiên footage thật, cut có ý nghĩa.
- **Tư liệu Nguồn & Phân loại (`T1`–`T6`):** `[Asset có sẵn: VA-16 + VA-11]` `[T6-CONTEMPORARY]` + `[T2-ILLUSTRATIVE]`
- **Ánh sáng, Bảng màu & Cue Âm thanh:** Museum quiet · BGM-11 reflective resolution hòa hợp motif A, space tại T271/T272; kết câu nhạc sau SIL-35. TBD-Soft-radio-motif optional chỉ trên ảnh minh họa VA-11 sau T272 nếu reprise nhạc chưa đủ; mặc định nhạc, bỏ shutter. **Khoảng không lời:** `SIL-34` sau T271 3.5s — Câu hỏi hiện một dòng gọn, mắt nhìn chiếc radio; không CTA chen vào; `SIL-35` sau T272 6s — Để radio trong tối, ánh sáng dịu xuống, không chữ subscribe.
- **Chuyển cảnh & Kiểm tra Safe Zone:** Crossfade `0.6 s` · Safe Zone sạch

### `S29`
- **Khớp Beat & Cụm từ neo:** B21 · VO=N/A (`Selected Sources`)
- **Thời lượng (`Window & ~s`):** 26:07 - 26:18 (~11.0s; ước lượng theo VO + khoảng không lời)
- **Cỡ cảnh & Bố cục:** WS · Bảng nguồn `BP-04` trên nền `#0F1216` căn lề `x=150`
- **Nội dung Hình ảnh & Lớp Chữ trên hình:** Ghi công đầy đủ `NARA / U.S. DoD DIMOC`, `USAF`, `U.S. Navy`, `CIA`, các tác giả **`CC BY / CC BY-SA`** (*`VA-09..12, VA-16..20`*), `0` mã nội bộ · `TEXT: chữ 25–28 pt đọc thoáng` (`dz=0.0`)
- **Mục đích Thị giác:** `[PROOF]` Minh bạch nguồn gốc và tuân thủ giấy phép `CC`
- **Chuyển động Máy & Đồ họa:** 11s nguồn đọc được, chia dòng hoặc hai plate nếu cần, không nhồi credits; attribution đầy đủ vẫn còn ở description/research notes. Cắt theo câu và điểm nhìn, không pan/zoom vô cớ; ưu tiên footage thật, cut có ý nghĩa.
- **Tư liệu Nguồn & Phân loại (`T1`–`T6`):** `[Asset Spec mới: T4 Selected Sources Card]` `[T4-EXPLANATORY]`
- **Ánh sáng, Bảng màu & Cue Âm thanh:** Obsidian `#0F1216` + Ivory · BGM-11 khác phrase, hạ nhẹ cho nguồn, không card-close. Không SFX; ưu tiên đọc nguồn.
- **Chuyển cảnh & Kiểm tra Safe Zone:** Crossfade `0.5 s` · Vùng `y: 110–745` sạch

### `S30`
- **Khớp Beat & Cụm từ neo:** B22 · `T273` CTA đề xuất (chờ đồng bộ 05/05b; fallback chữ CTA không VO)
- **Thời lượng (`Window & ~s`):** 26:18 - 26:33 (~15.0s; ước lượng theo VO + khoảng không lời)
- **Cỡ cảnh & Bố cục:** WS · Lề trái `WHERE THEY STOOD`, vùng phải `x > 640` trống sạch
- **Nội dung Hình ảnh & Lớp Chữ trên hình:** Tên Where They Stood lề trái; CTA chữ ngắn “More history through Vietnamese eyes · Subscribe” nếu chưa duyệt VO, hoặc bỏ chữ thừa khi đọc T273. Giữ 2/3 phải cho native video + Subscribe, không vẽ nút giả.
- **Mục đích Thị giác:** [CTA] Follow/subscribe hữu ích sau payoff, không làm gãy câu kết; dẫn tập tiếp theo.
- **Chuyển động Máy & Đồ họa:** 15s end screen: 0–1s nhạc nối, T273 CTA ~6–7s sau đó 7–8s không VO. Giữ vùng native end screen sạch, không vẽ nút giả. Cắt theo câu và điểm nhìn, không pan/zoom vô cớ; ưu tiên footage thật, cut có ý nghĩa.
- **Tư liệu Nguồn & Phân loại (`T1`–`T6`):** `[Asset có sẵn: nền mờ VA-07]` `[T4-EXPLANATORY]`
- **Ánh sáng, Bảng màu & Cue Âm thanh:** Obsidian sạch · BGM-11 end phrase, duck tự nhiên dưới T273; nổi nhẹ sau CTA, fade sạch 2s cuối. Không SFX CTA, không ding/subscribe bell; nhạc nâng rồi fade.
- **Chuyển cảnh & Kiểm tra Safe Zone:** Fade to black `1.0 s` · Vùng `x > 640` `0` đè chữ

---

## 2b. Phương án xử lý hình ảnh (`RULE-06-ALTERNATIVES`)

### `S01` — A
- **Phương án:** A
- **Mô tả Ý tưởng Thị giác & Chuyển động:** Mở bằng cận đài bán dẫn `VA-11` trong ánh sáng tối giản rồi mới cắt sang footage Trường Sơn (`S02`).
- **Đánh đổi:** Đúng nghịch lý `T01`, tạo motif callback mạnh về `S21` & `S28`; ít cảnh chiến trường ngay `0–3 s`.
- **Khuyến nghị:** Khuyến nghị

### `S01` — B
- **Phương án:** B
- **Mô tả Ý tưởng Thị giác & Chuyển động:** Mở bằng montage không quân từ `VF-03` trước rồi mới hiện đài bán dẫn.
- **Đánh đổi:** Bắt mắt kiểu video quân sự đại trà nhưng làm yếu bản sắc khám phá.
- **Khuyến nghị:**

### `S15` — A
- **Phương án:** A
- **Mô tả Ý tưởng Thị giác & Chuyển động:** Giữ `8–12 s` **tiếng gốc thật `VF-01`** (bối cảnh lịch sử chung, excerpt chờ xác minh) kèm phụ đề trích nguồn `"Archival Audio · U.S. DoD DIMOC"`.
- **Đánh đổi:** Có thể tạo chiều sâu lịch sử; cân gain sau nghe/đo, không nhạc đè, chờ xác minh excerpt.
- **Khuyến nghị:** Khuyến nghị

### `S15` — B
- **Phương án:** B
- **Mô tả Ý tưởng Thị giác & Chuyển động:** Tắt toàn bộ tiếng gốc `VF-01`, giữ hình câm 12s như một đoạn quan sát, không thêm VO.
- **Đánh đổi:** Đều âm sắc hơn nhưng mất khoảnh khắc *"lịch sử tự lên tiếng"*.
- **Khuyến nghị:**

---

## 3. Phụ thuộc & Kiểm tra Moving Preview (`Procedure 6`)

### 3.1. Kiểm kê Phụ thuộc (`Dependency Table`)
#### Footage lưu trữ (`VF-01..VF-07`), `S02, S06, S07, S14, S15, S17, S18, S20, S21, S23, S25..S27`
- **Trạng thái:** Có sẵn (`CONDITIONAL` do `320×240` `LOW-RES`)
- **Chứng cứ, quyền và đường dẫn/spec:** `assets/clips/VF-01..VF-07` (`PD-USGov`, `~45.5 MiB`, [`assets/MANIFEST.md`](assets/MANIFEST.md))
- **Phương án dự phòng hoặc trạng thái hình xem trước:** Cửa sổ `4:3` nền `#0E1217` thuần (`0` side-blur)
- **Phụ trách, khi nào dùng dự phòng và minh chứng cần có:** Layer 8 ưu tiên tìm bản `.mpeg` master nếu thấy vỡ hạt khi xem `1x`

#### Chân dung `Robert McNamara` (`VA-23`) & `William Westmoreland` (`VA-25`), `S04, S14`
- **Trạng thái:** Dự kiến (chưa tải do Commons `HTTP 429`)
- **Chứng cứ, quyền và đường dẫn/spec:** `PD-USGov` (NARA / DoD)
- **Phương án dự phòng hoặc trạng thái hình xem trước:** [Preview: Fallback] dùng ảnh bối cảnh với chữ tên, tuyệt đối không dùng người khác làm chân dung.
- **Phụ trách, khi nào dùng dự phòng và minh chứng cần có:** Tầng 6 bổ sung khi hết rate-limit

#### Đồ họa `T4` & Bản đồ `Natural Earth 3-stage`, `S05, S07, S08, S11, S24, S29, S30`
- **Trạng thái:** Dự kiến (dựng bằng `vidkit` theo chuẩn `EP-03`/`EP-06`)
- **Chứng cứ, quyền và đường dẫn/spec:** Nội bộ, kiểm `D-147`
- **Phương án dự phòng hoặc trạng thái hình xem trước:** Giữ Anti-Container (`D-217`)
- **Phụ trách, khi nào dùng dự phòng và minh chứng cần có:** Tầng 8 (`validate-production`)

#### Tư liệu phía Việt Nam (`Tier C`), `S10, S17, S19, S28`
- **Trạng thái:** Chờ xin phép (`🔴 PERMISSION REQUIRED`)
- **Chứng cứ, quyền và đường dẫn/spec:** [`../../02_SOURCE_DOSSIER.md`](../../02_SOURCE_DOSSIER.md#31-ưu-tiên-1--nhánh-việt-nam-khảo-sát-đầu-tiên--cảnh-báo-tier-c)
- **Phương án dự phòng hoặc trạng thái hình xem trước:** Bộ `VA-06..08, VA-14..16, VA-22` đã xác minh sạch quyền
- **Phụ trách, khi nào dùng dự phòng và minh chứng cần có:** Owner quyết định liên hệ Viện Phim VN / bảo tàng

### 3.2. Kiểm tra Đoạn Xem thử Chuyển động `60–90 s` (`Procedure 6 — Long 16:9`)
- **Áp dụng:** Bắt buộc (`Long 16:9`)
- **Đoạn chọn thử:** **3 đoạn bắt buộc 60–90s mỗi đoạn:** (A) S08–S10, chọn đoạn T51–T65 có deadpan/cảnh cửa sổ; (B) S17–S19, đoạn T119–T144 có chuyển góc nhìn và khoảng im; (C) S21–S22 callback → suy ngẫm. Thêm preview 30–45s đoạn kết S28–S30, kiểm CTA và nhạc. S15 nghe riêng insert..
- **Đường dẫn & cơ sở giọng:** Chờ gen batch TTS `Michael Tran` (`272` clip).
- **Trạng thái kiểm tra:** `Pending — chưa render preview`.

---

## 4. Kiểm tra Trước Cổng QG-6 (Evaluation Matrix)

- [ ] `[QG6-CRIT-1]`: Đủ `9` trường parser cho `S01..S30` (`B01..B20` + `Selected Sources` + `End Screen`).
- [ ] `[QG6-CRIT-2]`: `T1–T6` rõ ràng, `0` `T7`, `0` side-blur, loại `VF-08`, `VF-04` `mute` bắt buộc, `0` SFX nổ/máy bay giả trên footage câm.
- [ ] `[QG6-CRIT-3]`: Căn lại timecode `0.01 s` sau khi có take thật `Michael Tran` (`AA-23`).
- [ ] `[QG6-CRIT-4]`: Tách `Editorial Overlay` (`dz=0.0`), nhãn `CC`, bản đồ `Natural Earth 3-stage` (`D-147`).
- [ ] `[QG6-CRIT-5]`: Đồng bộ `1:1` **`S01..S30`** với [`06b_AUDIO_DESIGN.md`](06b_AUDIO_DESIGN.md).
- [ ] `[QG6-CRIT-6]`: Motif callback đài bán dẫn & đối chiếu `IBM` vs. Trường Sơn + phương án `§2b`.
- [ ] `[QG6-CRIT-7]`: Xuất `30/30` khung `preview/Snn_preview.jpg` & HTML review sau khi dựng `vidkit`.
- [ ] `[QG6-CRIT-8]`: Tách riêng `S29 Selected Sources` (`11 s`) và `S30 Native End Screen` (`15 s`).
- [ ] `[QG6-CRIT-9]`: Render & kiểm `60–90 s` moving preview (`Procedure 6`).
- [ ] `[QG6-CRIT-10]`: Hoàn tất phụ thuộc (`VA-23`, `VA-25`, master footage) trước `QG-7 → 🔴 HG-2`.


## 5. Review handoff v1.2 — kiểm experiential QC trước HG-2

- [ ] Render nháp toàn cảnh, nghe liên tục 1x; đánh dấu đoạn VO dồn, ảnh đứng, nhạc loop, âm lấn thoại. Không QG PASS từ số trường parser.
- [ ] Kiểm từng SIL-ID tồn tại đúng T-ID, thời gian không narrator đo theo waveform; không nhồi BGM/SFX vào vùng gần im. Nếu thiếu nhịp, sửa hình/nhạc/pause thay vì đọc nhanh.
- [ ] Kiểm khung hình thật tại từng subcut, cả video trải nghiệm phải có chủ thể mới khi ý mới; không frame slideshow hoặc gold border.
- [ ] Kiểm quyền, định danh, nguồn hình, biểu đồ và câu hook/title (giai thoại không được biến thành khẳng định nhân quả toàn chương trình); footage khớp bối cảnh, không thay bằng tư liệu lạc đề. ILL-NIGHT-WINDOW tạo như minh họa, không fake archive.
- [ ] Đồng bộ 05/05b nếu dùng T273, không thay cấu hình voice; xuất bảng cue timing theo take thật, nghe CTA và native end screen.
- Chỉ desk review hai attachment; chưa kiểm kho tài liệu, file footage, source dossier, parser vidkit, audio thật, hoặc render; QG-6/HG-2 OPEN.
