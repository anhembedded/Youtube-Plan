# 06b — Thiết kế Âm thanh (Audio Design & 4-Layer Mix — Bản dài 16:9)
<!-- LAYOUT: SECTIONS — không dùng bảng Markdown; dùng tiểu mục `###` và gạch đầu dòng (D-237, tables_to_sections.py) -->

<!-- SCHEMA: AUDIO_DESIGN_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS -->
- **Video:** The Billion-Dollar Electronic Fence That Was Fooled by a Transistor Radio (`mcnamara-electronic-fence-1966-1973`)
- **Định dạng:** Bản dài `16:9` (`1920×1080`, `30 fps`, **`~26:33` dự kiến** · đồng bộ `1:1` **`S01..S30`** với [`06_VISUAL_STORYBOARD.md`](06_VISUAL_STORYBOARD.md), chuẩn tham chiếu [`EP-06` `06b`](../../../tanks-and-armored-vehicles-of-vietnam-war/long/en/06b_AUDIO_DESIGN.md))
- **Hồ sơ Âm thanh (`ACTIVE_AUDIO_PROFILE`):** `Profile B: Long 16:9` · **`Michael Tran Vietnamese-American Voice`** (`EliyIyR0jlrh5WJTn4Vz`, `eleven_v4`) · dự phòng: `Viet Doan` (`tbLKqwAlNrjiwWmLpxI7`).
- **Độ dài VO dự kiến:** `~24:15.8` (3,528 từ / 272 clip v1.6) + `99.6s` tổng khoảng không lời mục tiêu + 12s insert + 11s nguồn + 15s end screen (CTA đề xuất nằm trong 15s) = `~26:33`. Take thật mới khóa thời lượng; không cộng đúp khoảng nghỉ trong take.
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes
- **Ngày lập:** `2026-12-20` <!-- FORMAT: YYYY-MM-DD -->
- **Cổng chất lượng:** `QG-6` (`EP-06 Craft Parity`)
- **Trạng thái:** ⏸️ **Needs Re-time vs. `v1.8`** (`05/05b` đã lên **`v1.8`**: `2,619` từ, `239` clip `T01..T239`, `~18:00.7` VO ước tính; mọi neo `T01..T273` / `SIL-01..35` của `v1.6.2` bên dưới **không còn hiệu lực** — giữ nguyên kiến trúc `4` lớp âm thanh, `VF-04 mute`, ứng viên `VF-01` archival audio, `NO-HUMOR ZONE` ở `B09/B11/B19`; chờ gen take thật `Michael Tran` và audition nhạc/SFX để căn lại timeline)

---

## 1. Kiến trúc Hòa âm 4 Lớp (`4-Layer Mix`) & Kỷ luật Tông (`AMN-13`)

- **Lớp 1 — Dialogue (Lời dẫn + `1` Archival Insert):** `272` tệp `T01..T272` (`Michael Tran · eleven_v4`, HPF `< 80 Hz`, de-ess nhẹ, đích `-14.0 LUFS (±1.0)` / `True Peak <= -1.0 dBTP`). **Chỉ S15 là ứng viên bật tiếng gốc lịch sử (8–12s)** nếu đã kiểm excerpt; gain theo meter/tai, nhãn Archival Audio · U.S. DoD DIMOC; nếu không phù hợp giữ hình câm. Không chồng khoảng lặng timeline lên khoảng lặng sẵn cuối take VO.
- **Lớp 2 — Room Tone & Ambience:** `SFX-25` (*room-tone-quiet*) chỉ dùng khi cần nối take, không phủ kín tập ở **`-36 dB`**; chuyển không gian sang **SFX-55** (hum minh họa, -34 dB tham chiếu) tại S12/S26 nếu có plate minh họa và SFX-53 chỉ trên plate minh họa phi tư liệu, không phủ lên footage; không dùng SFX-56 tại giai thoại radio.
- **Lớp 3 — BGM:** 7 cue kế thừa BGM-23/24/25/09/10/22/11 (chưa nghe độc lập). Không coi một cue chạy xuyên chương là đạt; chọn phrase khác, đổi phối khí, reprise motif radio cuối; có hẳn vùng tắt nhạc. Vùng hài giấy tờ có nhạc dry wit, vùng hậu quả/nhân văn dùng restraint hoặc im; không trailer hit, không nhạc khải hoàn. Mức v-m 12–26 dB nội bộ, điều chỉnh theo tai; nhạc có quyền nổi lên trong đoạn không lời và rút khi cần suy ngẫm.
- **Lớp 4 — Editorial SFX:** chọn theo ý đồ tò mò, bất ngờ, chuyển sắc thái, điểm dừng; không tick/shutter mặc định, không âm hoạt hình hoặc laugh track. Chỉ SFX-54 trên radio minh họa S01, không tái tạo giai thoại trong S21; SFX-55/53 trên plate minh họa riêng có phân biệt nguồn. Không hiệu ứng chiến trường giả trên footage câm hay tổ hợp âm tái hiện thủ pháp gây nhiễu. Cần audition trước khi gen mới.
- **Phân tách VO Tags với Audio Design:** Audio Tags `[...]` trong [`05b_VOICE_PRODUCTION.md`](05b_VOICE_PRODUCTION.md) chỉ đạo diễn xuất giọng đọc (`v1.6` Performance-First); toàn bộ SFX/ambience/BGM nằm riêng trong `06b`.

---

## Experience contract v1.2 — Silence is a scene, not a gap

- **Dự toán đồng bộ:** 3,528 từ / 272 clip VO gốc @145.4 WPM (~24:15.8) + 99.6s khoảng không lời mục tiêu (35 cue SIL-01–SIL-35) + 12s insert không narrator + 11s nguồn + 15s end screen = ~26:33. Đây là cửa sổ planning, không phải runtime đã đo. Silence cue được neo theo T-ID; nếu take đã có khoảng nghỉ đủ thì chỉ thêm phần thiếu, không kéo dài gượng. Không lấy độ dài cảnh làm lý do kéo ảnh đứng im hoặc tăng tốc đọc. Nếu nhịp cần khác, chỉnh sau audition đồng bộ cả 2 file/timeline.
- **Cảnh không lời thật sự:** SIL-08 (khán giả tự nghe/đoán trong ví dụ phòng ngủ), SIL-16 (chuyển từ máy tính sang ký ức con người), SIL-17 (lắng sau câu nhắc thương vong), SIL-23/SIL-24 (radio callback → nhân văn), SIL-25 (thành ngữ), SIL-27 (hai điểm nhìn), SIL-33/SIL-35 (danh hiệu/kết). Đây là những câu chuyện hình/nhạc tự kể, không phải tĩnh hình để lấp thời lượng. Không narration/caption chép VO, không lấp mọi khoảng im bằng SFX. Trong hold, để footage thật chuyển động hoặc dùng 1–2 shot đối lập có ý đồ, không chuyển động giả do zoom lặp.
- **Nhịp trong scene:** S01–S30 là cụm cảnh vĩ mô, không phải 30 ảnh giữ suốt 25 phút. Cut theo thay đổi ý câu; thường ~3–8s cho một ảnh/chi tiết nếu không có lý do giữ, footage thật có thể dài hơn nếu diễn tiến tự nhiên; hold SIL-ID là ngoại lệ có ý đồ, không cắt máy móc mỗi 3s. Không thỏa hiệp bằng ảnh/stock sai bối cảnh; nếu thiếu tài sản, tìm/generate minh họa thiết kế rõ nhãn và duyệt; không bịa tài liệu lịch sử.
- **CTA có lời, không phá payoff:** S30, sau T272 + SIL-35 và nguồn. Đề xuất T273 (B22, Michael Tran, file `T273_narrator_b22_01.mp3`); giữ nguyên T01–T272. Lời copy-ready:
  ```text
  [warmly] For more history through Vietnamese eyes, subscribe to Where They Stood. See you next time.
  ```
  Khoảng 6–7s, nằm trong 15s S30, không kéo end screen. Chờ cập nhật 05/05b, AA-22/23, audition và Owner duyệt trước gen. Nếu không duyệt T273, S30 giữ 15s có chữ CTA ngắn và native Subscribe, không tạo VO giả. S05 chỉ định vị kênh qua T21 (không xin subscribe giữa hook); không chant CTA, không nhắc “follow” kiểu mạng xã hội trong video YouTube.
- **Chất lượng trải nghiệm:** bản nháp phải nghe được nhạc chuyển động thật, đoạn nghỉ có cảm giác chứ không chỉ “-dB”, tiếng gốc không bị narration/bgm đè. Kiểm xem 1x không nhìn timecode: có đoạn khán giả tự khám phá, tự cười, tự suy ngẫm? Nếu không, QG-6 chưa đạt.

## 2. Bản đồ Âm thanh Chi tiết từng Shot (`S01..S30` · Dự toán tạm chờ TTS)

### `S01` (B01 · `T01–T02` · `0:00 - 0:15`)
- **BGM:** BGM-23 motif A: plucked soft + air, chỉ mở phrase sau T01; không trailer hit.
- **SFX / Ambience:** SFX-54 chỉ trên VA-11, ngắn 0.4–0.7s; không giả radio liên lạc. Room tone tùy cần.
- **Nhịp thở & Tông:** `SIL-01` trước T01 **0.5s** — Một click/dò sóng thiết kế rất ngắn trên ảnh đạo cụ, motif nhạc chưa vào hết

### `S02` (B01 · `T03–T07` · `0:15 - 0:45`)
- **BGM:** BGM-23 A biến thể sparse; hạ ở T05–T07, không nhịp kích động.
- **SFX / Ambience:** Không Foley trên footage; optional room tone SFX-25, chỉ nếu nối take cần.
- **Nhịp thở & Tông:** `SIL-02` sau T07 **2s** — BGM-23 rút pulse, chỉ còn harmonic tail; không âm chiến trường

### `S03` (B01 · `T08–T11` · `0:45 - 1:15`)
- **BGM:** BGM-23 A thưa, suspend ở SIL-03; hồi phrase sau T09.
- **SFX / Ambience:** TBD-Focus-air (optional), một swell trừu tượng tại SIL-03 nếu nhạc chưa đủ.
- **Nhịp thở & Tông:** `SIL-03` sau T08 **2.5s** — Nhạc treo nốt, một nhịp air swell trừu tượng, không voice

### `S04` (B02 · `T12–T15` · `1:15 - 1:40`)
- **BGM:** BGM-23 B discovery, nhịp acoustic nhẹ, tránh lặp đoạn mở.
- **SFX / Ambience:** SFX-04 một tick tại định nghĩa thật sự hiện lên; không tick từng câu.
- **Nhịp thở & Tông:** Căn theo câu liền nhau, không buộc chèn pause nếu không có ý đồ.

### `S05` (B02 · `T16–T22` · `1:40 - 2:35`)
- **BGM:** BGM-23 B rút nhịp trước câu hỏi; ấm nhẹ T21, không ép cao trào.
- **SFX / Ambience:** Không SFX mặc định; tương phản nhạc dừng là cue.
- **Nhịp thở & Tông:** `SIL-04` sau T19 **2.5s** — Rút nhạc, một nhịp tĩnh; không tick; `SIL-05` sau T22 **1s** — Để phrase nhạc tự khép

### `S06` (B03 · `T23–T29` · `2:35 - 3:12`)
- **BGM:** BGM-25 biến thể neutral/low pulse; không BGM-24 hóm hỉnh trên cảnh chiến tranh.
- **SFX / Ambience:** SFX-28 nhẹ chỉ trên cut giấy/timeline nếu có hình minh họa giấy, không trên footage.
- **Nhịp thở & Tông:** Căn theo câu liền nhau, không buộc chèn pause nếu không có ý đồ.

### `S07` (B04 · `T30–T43` · `3:12 - 4:32`)
- **BGM:** BGM-25 neutral analytical, đổi texture tại T35; rút sau T38.
- **SFX / Ambience:** TBD-Focus-air hoặc không, một airy transition khi đổi kết luận, không lặp.
- **Nhịp thở & Tông:** `SIL-06` sau T38 **3s** — BGM-25 tối giản; để khoảng trống sau nhận định

### `S08` (B05 · `T44–T54` · `4:32 - 5:42`)
- **BGM:** BGM-24 dry wit chỉ T48–T52, trước đó dùng BGM-25 neutral; hạ nhạc ở punchline.
- **SFX / Ambience:** SFX-28 một tiếng giấy trên typography bàn giấy nếu có chuyển động giấy; mặc định không SFX punchline, không tick liên tục.
- **Nhịp thở & Tông:** `SIL-07` sau T51 **0.8s** — Nhạc ngắt một phách; nếu take T52 đã có cười/pause đủ thì không cộng thêm

### `S09` (B06 · `T55–T60` · `5:42 - 6:13`)
- **BGM:** BGM-23 sparse mystery, tắt hoàn toàn T56–SIL-09; chỉ trở lại T60.
- **SFX / Ambience:** TBD-Night-window (1–2s) chỉ trên plate hiện đại minh họa sau T57; không tiếng giả chiến trường, không giải đáp nguồn tiếng.
- **Nhịp thở & Tông:** `SIL-08` sau T57 **5s** — Một tiếng lá xao động rất nhẹ ngoài cửa sổ, không lộ đáp án, không nhạc; `SIL-09` sau T59 **1.5s** — Không stinger/cười hộ; motif nhạc trở lại sau T60

### `S10` (B06 · `T61–T73` · `6:13 - 7:20`)
- **BGM:** BGM-23 discovery thưa, tắt pulse trước T70; đoạn hậu quả dùng BGM-09 tối giản hoặc im.
- **SFX / Ambience:** TBD-Focus-air rất nhẹ tại reveal hiện vật T65 nếu cần; không cơ khí kích hoạt/âm chiến sự.
- **Nhịp thở & Tông:** `SIL-10` sau T65 **3s** — Nhạc mỏng, texture gỗ/air trừu tượng mở nhẹ; không tiếng kích hoạt cảm biến; `SIL-11` trước T70 **1.5s** — Tắt pulse, không impact

### `S11` (B07 · `T74–T81` · `7:20 - 8:02`)
- **BGM:** BGM-25 industrial scale, một đoạn khác S06–07, không loop lộ.
- **SFX / Ambience:** TBD-Soft-transition một tonal texture trên đồ họa định vị, không tiếng máy bay.
- **Nhịp thở & Tông:** Căn theo câu liền nhau, không buộc chèn pause nếu không có ý đồ.

### `S12` (B07 · `T82–T88` · `8:02 - 8:45`)
- **BGM:** BGM-24 dry wit riêng T82–T83; sang BGM-25 restrained ở T84–T88.
- **SFX / Ambience:** SFX-55 hum thiết kế trên plate máy tính có nhãn minh họa, không biểu diễn máy hoạt động đúng lịch sử; tắt gần punchline.
- **Nhịp thở & Tông:** `SIL-12` sau T83 **0.8s** — Rút nhạc một nhịp, không laugh track

### `S13` (B08 · `T89–T95` · `8:45 - 9:28`)
- **BGM:** BGM-24 understated trước T93; hard musical stop ở SIL-13, T94–T95 không hài.
- **SFX / Ambience:** Không SFX động vật, pinball, cartoon, hoặc impact; dùng im lặng làm điểm chuyển.
- **Nhịp thở & Tông:** `SIL-13` sau T93 **2s** — Cắt nhạc hóm; giữ tail rồi khoảng gần im trước T94

### `S14` (B09 · `T96–T100` · `9:28 - 9:55`)
- **BGM:** BGM-09 restrained, không trống chiến tranh, rút ra trước S15.
- **SFX / Ambience:** Không SFX, footage mute, không room tone giả hiện trường.
- **Nhịp thở & Tông:** Căn theo câu liền nhau, không buộc chèn pause nếu không có ý đồ.

### `S15` (B09 · VF-01 archival insert · VO=N/A · `9:55 - 10:07`)
- **BGM:** BGM OFF trong toàn insert; không chèn SFX, chỉ tiếng gốc có xác minh hoặc bản mute fallback.
- **SFX / Ambience:** Không SFX, không BGM. VF-01 tiếng gốc độc lập, kiểm nguồn và phụ đề; gain theo tai/meter, không đóng đinh -6 dB.
- **Nhịp thở & Tông:** 12s không narrator; nguồn tự kể, fallback footage câm với khoảng tĩnh.

### `S16` (B09 · `T101–T113` · `10:07 - 11:19`)
- **BGM:** BGM-09 neutral, giữ nốt T105–T106, tan ở SIL-15; không nhạc dâng vào chiến tranh.
- **SFX / Ambience:** Không hit. optional SFX-25 nối VO nếu cần.
- **Nhịp thở & Tông:** `SIL-14` sau T106 **1.5s** — Một nốt thấp giữ, không hit, không nhạc hả hê; `SIL-15` sau T113 **3s** — BGM-09 tan hết, gần im rồi motif mới S17

### `S17` (B10–B11 · `T114–T128` · `11:19 - 12:50`)
- **BGM:** BGM-23 phiên bản nhân văn/ấm và thưa, hoặc cue mới C nếu audition chưa đạt; bỏ BGM ở SIL-16.
- **SFX / Ambience:** SFX-53 ambience rừng chỉ trên plate minh họa riêng có ghi rõ Designed ambience; không gắn lên footage câm. SIL-16 để ambience kể.
- **Nhịp thở & Tông:** `SIL-16` sau T119 **7s** — Ambience rừng minh họa trên plate phi tư liệu riêng; không gán tiếng vào phim câm; không VO/BGM trong 7s

### `S18` (B11 · `T129–T140` · `12:50 - 13:49`)
- **BGM:** BGM-09 rất thưa, hoàn toàn off tại SIL-17/SIL-18; không piano buồn thao túng cảm xúc.
- **SFX / Ambience:** SIL-17/SIL-18 gần im, không nhạc và sound giả chiến tranh. Nếu dùng SFX-53/42 ngoài hold chỉ trên plate minh họa, không trên tư liệu.
- **Nhịp thở & Tông:** `SIL-17` sau T132 **4s** — Không BGM/SFX, gần im, room tone tối thiểu nếu cần; `SIL-18` sau T138 **2.5s** — Nhạc chỉ trở lại ở T139, tail êm

### `S19` (B12 · `T141–T154` · `13:49 - 15:11`)
- **BGM:** BGM-23 phiên bản nhân văn không vui, hoặc C; rút khi nhắc hiểm nguy.
- **SFX / Ambience:** Không thiết kế âm bom/mìn; optional nền nhạc đơn độc, không giả tiếng địa điểm.
- **Nhịp thở & Tông:** `SIL-19` sau T144 **2.5s** — Một âm nền ấm rất nhẹ, không fanfare; `SIL-20` sau T154 **3s** — Nhạc rút, không Foley nguy hiểm

### `S20` (B13 · `T155–T173` · `15:11 - 16:25`)
- **BGM:** BGM-23 sparse discovery, motif A quay lại rất nhỏ cuối cảnh; không nhạc căng thriller.
- **SFX / Ambience:** SFX-28 optional nếu có nhãn giấy minh họa chuyển động thật; không âm thao tác.
- **Nhịp thở & Tông:** `SIL-21` sau T159 **2s** — Nhạc mỏng tới mức gần im; không sound giả tái dựng; `SIL-22` sau T173 **2.5s** — Motif câu hỏi trở lại rất nhẹ, không reveal hit

### `S21` (B14 · `T174–T189` · `16:25 - 17:49`)
- **BGM:** BGM-23 A reprise trung tính T174–T179; T180–T189 BGM-09 restraint hoặc im, tuyệt đối không BGM-24.
- **SFX / Ambience:** Không dùng SFX-54 tuning hay SFX-56 máy phát tại callback lịch sử; chỉ motif nhạc, ngắt ở SIL-24. Không tạo chuỗi thao tác.
- **Nhịp thở & Tông:** `SIL-23` sau T179 **3s** — Reprise motif radio bằng nhạc, không tuning/máy phát như hiệu ứng thao tác; không cười; `SIL-24` sau T188 **4s** — Nhạc tắt hẳn, không thiết kế tiếng bom/động cơ; gần im

### `S22` (B14 · `T190–T197` · `17:49 - 18:35`)
- **BGM:** BGM-09 hoặc BGM-22 sparse reflective, không nhạc hài, để câu thành ngữ tự lắng.
- **SFX / Ambience:** Không Foley minh họa nghĩa đen; nhạc/im lặng kể.
- **Nhịp thở & Tông:** `SIL-25` sau T197 **4s** — Một đuôi hòa âm êm, rồi khoảng gần im; không punchline

### `S23` (B15 · `T198–T216` · `18:35 - 20:16`)
- **BGM:** BGM-09 restraint; nửa đối chiếu nguồn trung tính; chỉ đổi BGM-10 sau S23.
- **SFX / Ambience:** Không SFX trên tư liệu; có thể một texture gió trừu tượng trên plate riêng, không giả tiếng suối lịch sử.
- **Nhịp thở & Tông:** `SIL-26` sau T207 **3s** — Ambience dừng, một khoảng gần im; nhạc trở lại nhẹ khi đổi nguồn; `SIL-27` sau T216 **6s** — Nhạc khép phrase trước màu công sở S24

### `S24` (B16 · `T217–T234` · `20:16 - 21:57`)
- **BGM:** BGM-10 dry office cue, nghỉ ở payoff, trở về neutral analytic T221 trở đi, không tiếng thắng lợi.
- **SFX / Ambience:** SFX-04 optional một tick cho đồ họa nguồn đã kiểm; không nhiều tick, không tiếng cười.
- **Nhịp thở & Tông:** `SIL-28` sau T220 **1s** — Deadpan: nhạc ngắt một nhịp, không meme effect; `SIL-29` sau T230 **3s** — Nhạc ngừng pulse, không tiếng tick, dành thời gian đọc

### `S25` (B17 · `T235–T245` · `21:57 - 23:00`)
- **BGM:** BGM-22 biến thể reflective, không nhạc khải hoàn; nếu cue quá bi tráng dùng C.
- **SFX / Ambience:** Không SFX, nhạc và montage đủ.
- **Nhịp thở & Tông:** `SIL-30` sau T239 **3s** — Nhạc chuyển từ phân tích sang reflective; không khải hoàn

### `S26` (B18 · `T246–T254` · `23:00 - 24:03`)
- **BGM:** BGM-25 sparse reprise (máy tính) → BGM-22 reflective, dừng ở SIL-31.
- **SFX / Ambience:** SFX-55 hum trên plate minh họa máy tính nếu thật sự giúp chuyển, fade theo nhạc; bỏ SFX-05 đóng dự án.
- **Nhịp thở & Tông:** `SIL-31` sau T253 **3s** — Hum minh họa fade trên plate riêng; 1s gần im, không tiếng tắt máy lịch sử giả

### `S27` (B19 · `T255–T266` · `24:03 - 25:22`)
- **BGM:** BGM-22 trang trọng tiết chế, không sad swell trên danh hiệu hoặc hậu quả.
- **SFX / Ambience:** Không hiệu ứng danh hiệu, không shutter, tránh mọi âm gây kịch tính.
- **Nhịp thở & Tông:** `SIL-32` trước T264 **2s** — BGM-22 thưa, không cao trào ép cảm xúc; `SIL-33` sau T266 **4s** — Nhạc nhẹ rút về một nốt, không hiệu ứng

### `S28` (B20 · `T267–T272` · `25:22 - 26:07`)
- **BGM:** BGM-11 reflective resolution hòa hợp motif A, space tại T271/T272; kết câu nhạc sau SIL-35.
- **SFX / Ambience:** TBD-Soft-radio-motif optional chỉ trên ảnh minh họa VA-11 sau T272 nếu reprise nhạc chưa đủ; mặc định nhạc, bỏ shutter.
- **Nhịp thở & Tông:** `SIL-34` sau T271 **3.5s** — Motif mở treo, sau đó T272 kết tự nhiên; `SIL-35` sau T272 **6s** — BGM-11 kết phrase, giữ tiếng nhạc thật sự kể trong khoảng lặng

### `S29` (Selected Sources · VO=N/A · `26:07 - 26:18`)
- **BGM:** BGM-11 khác phrase, hạ nhẹ cho nguồn, không card-close.
- **SFX / Ambience:** Không SFX; ưu tiên đọc nguồn.
- **Nhịp thở & Tông:** 11s không VO; nhìn nguồn, không kéo nhạc lặp.

### `S30` (B22 · CTA T273 đề xuất / no-VO fallback · `26:18 - 26:33`)
- **BGM:** BGM-11 end phrase, duck tự nhiên dưới T273; nổi nhẹ sau CTA, fade sạch 2s cuối.
- **SFX / Ambience:** Không SFX CTA, không ding/subscribe bell; nhạc nâng rồi fade.
- **Nhịp thở & Tông:** CTA T273 ~6.2s trong 15s, vào sau 1s; phần còn lại không VO, giữ end screen.

### 2b. Danh mục Âm thanh & Nhạc cần audition/tạo mới (chờ Owner duyệt credits)

Không đăng ký mã kho mới khi chưa check stock; **TBD** là ID thiết kế, Gemini cần cấp ID hợp lệ nếu tạo. Dùng kho nếu nghe phù hợp, không chấp nhận chỉ vì tồn tại. Mọi âm thiết kế phải khác nguồn gốc lịch sử.

#### SFX-53 — Ambience rừng minh họa
- **Shot:** S17 (SIL-16), chỉ plate minh họa riêng.
- **Prompt:** Soft tropical mountain forest night ambience, subdued leaf rustle and very distant insects, spacious but unobtrusive, no voices, no motors, no combat, no dramatic music.
- **Độ dài:** 20–30s; dùng excerpt và crossfade, không phủ cả chương.

#### SFX-54 — Radio motif (minh họa đạo cụ)
- **Shot:** S01 ONLY; không S21.
- **Prompt:** One gentle mechanical click followed by a very brief soft analog static texture from an old household radio, intimate dry close-up, no words, no identifiable transmission, no music.
- **Độ dài:** 1–2s; dùng đúng điểm nhìn, không mô phỏng hoạt động quân sự.

#### SFX-55 — Không gian máy tính minh họa
- **Shot:** S12/S26 nếu có plate minh họa.
- **Prompt:** Restrained low electrical room hum, warm analog texture, no rhythmic pattern, no alarms, no relay sequence, soft natural decay.
- **Độ dài:** 15–20s; không gán là âm IBM lịch sử.

#### TBD-Focus-air / TBD-Soft-transition (optional, test chung 1 cue)
- **Shot:** S03/S07/S10/S11.
- **Prompt:** A tiny airy tonal swell, soft felt-like transient, gentle rise and natural decay, curious rather than suspenseful, no bass impact, no whoosh, no musical chord requiring a key.
- **Độ dài:** 1–2s; nếu nhạc tự chuyển tốt thì bỏ.

#### TBD-Night-window — Ví dụ tiếng động ngoài phòng ngủ
- **Shot:** S09 / SIL-08.
- **Prompt:** Subtle ambiguous soft rustling outside a quiet bedroom window at night, brief and natural, no recognizable animal, footsteps, speech, music, or jump scare; a little space afterwards.
- **Độ dài:** 3s; dùng 1–2s âm rồi giữ phần còn lại của hold 5s; giữ câu hỏi cho khán giả, không gán âm vào lịch sử.

#### TBD-Soft-radio-motif (optional, default off)
- **Shot:** S28 / SIL-35; nếu BGM-11 chưa reprise được motif.
- **Prompt:** Short abstract warm tonal echo reminiscent of the opening radio texture, delicate nostalgic resonance, no simulated radio transmission, no voices, no recognizable song, fades into silence.
- **Độ dài:** 1–2s; không phá câu kết.

#### SFX-56 — Không sử dụng
- Máy phát xa đã loại khỏi S21; không gen, không dùng để mô phỏng giai thoại.

#### Music audition — 3 brief biến thể (chỉ tạo nếu kho không đạt)
- **A (BGM-23/11 alternative; S01–S05, S21, S28–S30):** Original intimate discovery score, sparse plucked acoustic instruments and warm soft synth, short distinctive three-note motif, conversational lightness, long natural phrase endings, no vocals, no military march, alternate sparse and gently open versions, reflective reprise for ending. Chọn phrase khác giữa mở/kết; không lặp 1 loop.
- **B (BGM-24/10 alternative; S08/S12/S13/S24):** Understated dry office comedy instrumental, light brush percussion and short plucked notes, curious smart humor, plenty of space for deadpan pauses, no cartoon sound, no comedic sting, no vocals. Chỉ dùng đoạn hài phi bạo lực.
- **C (BGM-09/22 alternative; S17–S27):** Human-centered reflective score with quiet warm strings, soft textured harmony, sparse notes and room to breathe, no tragic swell, no patriotic or victorious cadence, no battle sounds or vocals. Ba variation: nearly silent, warm discovery, reflective resolution.
- **Deliverable:** nếu gen nhạc mới, đề xuất 60–120s/cue hoặc dài hơn theo phrase, instrumental, có clean ending; kiểm hòa âm khi crossfade, quyền và stock trước duyệt. Không mặc định music model, không tiêu credits.

### 2c. Chính sách Âm thanh Gốc của `7` Clip Phim Lưu trữ (`VF-01..VF-07` — báo cáo đầu vào đã quét `Scribe v2`; chưa đối chiếu độc lập)

- **`VF-01` (The Battle of Khe Sanh, gov.dod.dimoc.20051):** S15 chỉ dùng excerpt bối cảnh phi thao tác đã kiểm transcript, quyền và In/Out; lời gốc độc lập, BGM/SFX OFF. Nếu không đạt, 12s hình câm; không xác nhận nguồn đã kiểm độc lập. S02/S14/S23/S27 luôn mute.
- **`VF-02` (*Why Vietnam? 1965*) — `MUTE`:** tuyên truyền Chiến tranh Lạnh (*Mussolini, Ethiopia, Austria 1950*) — lạc đề.
- **`VF-03` (*Staff Film Report 66-21A*) — `MUTE`:** trực thăng tải thương & *Exercise Lexington* Long Thành — chỉ dùng hình câm.
- **`VF-04` (*Screaming Eagles in Vietnam 1967*) — ⚠️ `MUTE` BẮT BUỘC (`[BAN-02]`/`[BAN-05]`):** chứa ngôn từ tuyên truyền nặng (*"infested with Viet Cong... like a disease"*). Tuyệt đối không đưa tiếng gốc vào video.
- **`VF-05` (*Staff Film Report 66-27A*) — `MUTE`:** pháo `105 mm` Tây Nguyên — chỉ dùng hình câm.
- **`VF-06` (*Big Picture: Not for Conquest*) — `MUTE`:** Chiến tranh Lạnh / `BMEWS` / `SAC` (không phải VN).
- **`VF-07` (*Big Picture: Partners in Freedom*) — `MUTE`:** **`NATO / Exercise Big Lift 1963`** (châu Âu, không phải VN) — không dùng ở `B04` khi chưa kiểm lại `In/Out`.

---

## 3. Chuẩn Kỹ thuật Trộn Âm Xuất bản (Mastering Specifications — `RULE-06-AUDIO-STANDARD`)

### Giọng
- **Kế hoạch và đơn vị:** `−14.0 LUFS` đích giọng sạch (HPF `< 80 Hz`, de-ess nhẹ); đỉnh thực `≤ −1.0 dBTP`
- **Kiểm tra cần làm:** Đồng nhất giữa `272` tệp lẻ `D-212`, kiểm nối âm `VF-01` (`S15`) sang `Michael Tran`
- **Kết quả đo/nghe nếu có:** `Chưa đo — chờ gen full batch TTS Michael Tran`

### Nhạc, môi trường và SFX
- **Kế hoạch và đơn vị:** `v-m` tách `12–26 dB` (`D-138`); SFX-25 tùy cần; S15 lời gốc cân theo take, không nhạc; gain tham chiếu cũ -6 dB không bắt buộc
- **Kiểm tra cần làm:** Cân bằng `BGM`, ducking `attack 120 ms / release 450 ms`, không chồng khoảng lặng lên cuối take VO
- **Kết quả đo/nghe nếu có:** `Chưa đo — chờ dựng timeline & mix Tầng 8`

### Tổng thể xuất bản
- **Kế hoạch và đơn vị:** `−14 LUFS integrated (±1.0 LUFS)`, `≤ −1 dBTP` (mục tiêu nội bộ, không cam kết chuẩn bắt buộc YouTube)
- **Kiểm tra cần làm:** Tầng 8 đo file xuất bằng `vidkit`/ffmpeg, nghe bản phối `1x` và ghi vào `08_FINAL_QC.md`
- **Kết quả đo/nghe nếu có:** `Chờ bản xuất`


## 4. Review handoff v1.2 — Sound is storytelling

- [ ] Audition từng cue BGM-23/24/25/09/10/22/11; kiểm phrase và variation, quyết định stock hoặc nhạc mới theo brief §2b. Không tick every transition, không dùng một nền xuyên cả chương vì tiện.
- [ ] Bản thử 1: chỉ VO + nhạc; bản thử 2: thêm SFX/ambience có động cơ. Nghe liền 60–90s theo cụm S08–S10, S17–S19, S21–S22; ưu tiên bản giàu trải nghiệm hơn, không lấy số lượng SFX làm chỉ tiêu.
- [ ] Kiểm SIL-01–SIL-35 theo waveform & picture: khoảng im thật, nhạc dừng/rút đúng chỗ, chừa tiếng cười tự nhiên đã có trong take, không chồng khoảng nghỉ. S15 không narration, không BGM hoặc SFX nếu tiếng gốc; kiểm excerpt.
- [ ] Kiểm S28–S30: kết câu trước, CTA sau; đo CTA vừa 15s, end screen vẫn đọc được và âm fade hết. Không chạy T273 hoặc nhạc mới chưa duyệt.
- [ ] Đo file export thật, nghe qua loa điện thoại và tai nghe; kiểm mono, dải động tự nhiên, không pumping; target loudness của toàn mix, không ép mọi clip VO cùng loudness.
- Chưa chạy check_stock, chưa tạo âm thanh hoặc TTS, chưa mix hay đo. Mọi cue TBD, thiết kế minh họa, timing và CTA là proposal cụ thể chờ duyệt, không chứng nhận kho hoặc quyền. QG-6 OPEN.
