# 06b — Bản Thiết kế Âm thanh & Nhạc nền (Audio Design & Soundscape — Bản dài 16:9 `v2.1`)

<!-- SCHEMA: AUDIO_DESIGN_V3 -->
<!-- REQUIRED: VIDEO_TITLE, VIDEO_SLUG, FORMAT, NICHE_NAME, DATE, STATUS -->
- **Video:** The Weapons of the Vietnam War Explained (`weapons-of-the-vietnam-war-explained`)
- **Định dạng:** Bản dài 16:9 <!-- ENUM: "Bản dài 16:9", "Bản ngắn 9:16" -->
- **Hồ sơ Âm thanh (`ACTIVE_AUDIO_PROFILE`):** `Profile B: Long 16:9 · Natural Runtime (8:46 / 526 s)` · Ngôn ngữ nguồn: Tiếng Anh (`Track EN`, `Chuck Miller`, `Eleven v4`, `94/94` tệp `D-212` = `433.28 s` thoại thô). Cập nhật theo **`DIRECTOR REVIEW — Layer 6 Creative Revision` + `D-216 Archival Footage Integration`** (`2026-12-12`): chuyển trọng tâm âm nhạc từ tài liệu quân sự trầm buồn sang **Historical Adventure & Discovery**, rút bỏ `67 s` khoảng trống độn thừa, thiết kế bộ nhạc mới **`BGM-23..26`** kèm **`SFX-51..52`**, và quy định **tắt hoàn toàn âm thanh gốc / không lồng tiếng súng-trực thăng giả trên `13` clip `VF-02..VF-13`** (`[BAN-06]`).
- **Ngách:** AMN-13_Vietnam-War-Vietnamese-Eyes
- **Ngày lập:** 2026-12-12 <!-- FORMAT: YYYY-MM-DD -->
- **Cổng chất lượng:** `QG-6` (đồng hành cùng [`06_VISUAL_STORYBOARD.md`](06_VISUAL_STORYBOARD.md) `v3.0`)
- **Trạng thái:** 🟢 Pass (QG-6 · v2.1 kèm Spec tạo mới + Fallback kho cho `BGM-23..26` & `SFX-51..52`) <!-- ENUM: "🟡 Draft", "🟢 Pass (QG-6)" -->

---

## 1. Ý đồ Nghe và Đánh giá lại Kho Nhạc Hiện có (`Director Review` Response)

- **Thẩm định lại kho nhạc cũ (`BGM-01..22`):** Kho hiện có của `AMN-13` được viết chủ yếu cho series *Strategic Hamlet* & *Vịnh Bắc Bộ* (`BGM-02..05` chậm sâu hoài niệm, `BGM-10` văn phòng đêm, `BGM-19` bi thương trầm u). Nếu giữ nguyên `BGM-19` và `BGM-02..05` làm xương sống cho tập mở đầu Trụ cột `01` (*Military Encyclopedia* — `D-215`), tổng thể sẽ bị cảm giác nặng nề đồng dạng như phim điều tra chính trị thay vì **khám phá lịch sử giàu sức sống (*Historical Adventure & Discovery*)**.
- **Chiến lược Âm thanh 6 Sắc thái Mới:**
  1. **Curiosity & Kinetic Discovery (`SEQ-00..01`, `0:00–1:59` + reprise `B22`):** Nhịp *pizzicato* & marimba nhẹ lôi cuốn như mở trang nhật ký khám phá (`BGM-23`, cần tạo mới), dẫn dắt nhịp cắt hình khối mở màn mà không biến thành nhạc giao tranh.
  2. **Light Wit & Provenance Intrigue (`SEQ-02` `B06–B08` & `SEQ-03` `K-50M`, `1:59–4:28`):** Bassoon/pizzicato tinh nghịch khi bông đùa dáng `"hunting display"` của `M79` và theo dõi phả hệ *"family tree"* `K-50M` (`BGM-24`, cần tạo mới) — đối lập rõ rệt khi **rút sạch nhạc** sang `BGM-10` tối giản tại `B09` (`3:02–3:24`, hậu quả mìn).
  3. **Industrial Scale vs. Human Reflection (`SEQ-04..05`, `4:28–6:47`):** Cello trầm kết hợp nhịp xưởng công nghiệp kiềm chế cho thiết giáp/pháo (`BGM-25`, cần tạo mới), nhưng **tước hoàn toàn tầng trầm tại `B17` (`VA-23` `Biên Hòa 1969`)** nhường `1.5 s` im lặng vào piano mộc một bè ngắm con người bên khẩu pháo khổng lồ.
  4. **Cinematic Horizon Expansion (`SEQ-06` *War in the Sky*, `6:47–7:56`):** Dàn dây & kèn đồng xa ngân rộng mở dần theo độ cao (`BGM-26`, cần tạo mới), nở trọn vẹn trong **`8.9 s` khoảng trời không lời của `B21` (`7:47–7:56`)** rồi nối mượt vào vòng kết `BGM-23` *(tạo mới)* → `BGM-11`.
- **Nguyên tắc Nguồn & Phi Thao tác (`D-100`, `D-142`, `[BAN-06]`, `D-216`):** `100%` `BGM` & `SFX` là âm thanh thiết kế sẵn (tự tạo theo `D-100`), tuyệt đối **không** dùng tiếng súng đạn, bom nổ, cánh quạt trực thăng hay tiếng kéo khóa nòng giả. Trên toàn bộ **`13` đoạn phim lưu trữ `VF-02..VF-13`** (đã tách/tắt âm gốc ở Tầng 2 — đa số là phim câm `16mm` NARA/DASPO, riêng `VF-04/04b/13` đã stripped audio), **chỉ chạy giọng `VO` + nhạc `BGM` + sàn `SFX-25` `-36 dBFS` (`SFX-52` *(cần tạo mới)* gió nền nhẹ ở *Sky*)**, tuyệt đối không ghép tiếng động chiến đấu nhân tạo lên phim lịch sử.
- **Chỉ giữ Khoảng lặng Có Lý do (cắt `~67 s` đệm thừa, tổng chạy `8:46` / `526 s`):** Nhịp thoại thường chỉ chừa `~0.38 s` giữa câu; khoảng lặng & thở hình dài chỉ đặt tại `B04` (`0.8 s` nhìn hầm `VA-04`), `B08` (`0.8 s + 1.2 s` đống `VA-50`), `B10` (`0.8 s` so khớp silhouette `PPSh/K-50M`), `B17` (`1.5 s + 2.5 s` Biên Hòa `VA-23`), `B21` (`8.9 s` cầu nhạc bầu trời), và `B22` (`3.2 s` đọng cuối trên `VA-50`).

---

## 2. Kế hoạch Âm thanh 4 Lớp Chi tiết (Four-Layer Audio Plan)

### Lớp 1: Giọng đọc (Voiceover — VO)
<!-- REQUIRED: VO_PARAMS -->
- **Giọng và cơ sở đo thật:** Sử dụng nguyên vẹn **`94/94` tệp MP3 `Chuck Miller` (`Eleven v4`)** tại `assets/audio/T01_narrator_b01_01.mp3`..`T94_narrator_b22_04.mp3` (`433.28 s` thoại thô, `8.24 MiB`, `0` lỗi giải mã `ffmpeg`, loudness thô avg `-24.7 LUFS`, peak max `-1.2 dBFS`). Không sửa chữ hay retime giọng; sắp xếp lại khoảng nghỉ giây `D-212` từ `9:53` xuống nhịp tự nhiên **`8:46` (`526 s`)** (`433.28 s` thoại + `34.2 s` nghỉ tự nhiên giữa câu + `33.52 s` khoảng thở hình có chủ đích + `25 s` `B23`).
- **Ducking (`pack.json` `bed_below_db` / `D-135`, `D-138`):** Lời bình chuẩn hóa **`-14.2 LUFS`**; nhạc nền tự động lùi `-19 dB` đến `-26 dB` dưới VO khi đang đọc và mở dần lên `-15 dB` đến `-18 dBFS` ở các khoảng thở hình/nhạc (`B17`, `B21`, `B22` cuối, `B23`).

### Lớp 2: Nhạc nền, Độ liền mạch & Bảng Phân bổ (`BGM Track & Reset Plan`)
<!-- REQUIRED: BGM_TRACKS_TABLE -->
| Khung thời gian | Chặng / Beat | Mã bản nhạc chính (`BGM-nn`) | Dự phòng có sẵn nếu Owner chưa tạo | Vai trò kể chuyện (`Adventure & Discovery`) | Mức không VO | Mức dưới VO | Chuyển nhạc |
| :---: | :---: | :--- | :--- | :--- | :---: | :---: | :--- |
| `0:00 - 1:59` | `SEQ-00` (`B01`) + `SEQ-01` (`B02..B05`) | **`BGM-23`** *(cần tạo mới — Curious Kinetic Discovery)* | Fallback kho: `BGM-21a` (`68 BPM` pizzicato) | Pickup hứng khởi khớp 5 cú cắt mở đầu; giữ nhịp kể tò mò gọn xuyên suốt chương Súng Bộ binh | `-18 dBFS` | `-20 dB` | Crossfade gọn sang `BGM-24` tại `1:59` |
| `1:59 - 3:02` | `SEQ-02` (`B06..B08` — M79, M60/RPD, Coburg) | **`BGM-24`** *(cần tạo mới — Light Wit & Detective Groove)* | Fallback kho: `BGM-03` | Nét duyên nhẹ ở cú đánh lừa thị giác `M79` & độ động đa nền tảng; fade gọn 1.5s cuối `B08` | `-20 dBFS` | `-21 dB` | Rút sạch hết cuối `B08` (`3:01`) trước `B09` |
| `3:02 - 3:24` | `SEQ-02` (`B09` — Mìn & Hậu quả) | **`BGM-10`** (`BGM-10_office-night.mp3`, **đã có trong kho**) | — (`có sẵn`) | Low pad cực mỏng để hạ hẳn nhịp đùa, trả đúng sự trang nghiêm cho `[F-11]` | `-28 dBFS` | `-26 dB` | Dứt vào `0.8 s` lặng đầu `B10` (`3:24`) |
| `3:24 - 4:28` | `SEQ-03` (`B10..B12` — `K-50M` Provenance Investigation) | **`BGM-24`** *(cần tạo mới — Detective Curiosity reprise)* | Fallback kho: `BGM-04` | Dẫn mạch khám phá phả hệ 4 quốc gia (`1941 -> Type 50 -> 1962 Z1 + MAT-49`) mượt mà như phim phá án | `-19 dBFS` | `-21 dB` | Rút êm `1.2 s` cuối `B12` (`4:27`) chuẩn bị cú nổ quy mô |
| `4:28 - 6:47` | `SEQ-04` (`B13..B15`) + `SEQ-05` (`B16..B18`) | **`BGM-25`** *(cần tạo mới — Industrial Tonnage & Gravity)* | Fallback kho: `BGM-19` (`take2`) | Trọng lượng sắt thép thiết giáp & pháo binh; **cắt toàn bộ tầng bass tại `B17` (`1.5 s` im)** chừa piano/room tone cho con người Biên Hòa | `-20 dBFS` | `-23 dB` | Tilt lên trời `S42` nối **`SFX-52` + `L-cut` sang `BGM-26`** ở `6:45` |
| `6:47 - 7:56` | `SEQ-06` (`B19..B21` — *War in the Sky*) | **`BGM-26`** *(cần tạo mới — Airborne Wonder & Horizon Swell)* | Fallback kho: `BGM-05` | Không gian rộng mở cho 3 thế hệ trực thăng & `B-52`; **nở cao trào cảm xúc ở `8.9 s` không lời của `B21`** | `-15 dBFS` (`B21`) | `-19 dB` | Giải quyết thẳng về motif mở `BGM-23` tại `7:56` |
| `7:56 - 8:21` | `SEQ-07` (`B22` — Collection Callback) | **`BGM-23`** *(cần tạo mới — Warm Theme Reprise)* | Fallback kho: `BGM-21a` | Đóng vòng tròn hình–nhạc từ thế hệ 40s–60s–Hạt nhân sang hồi ức `VA-50` (`3.2 s` ngắm cuối) | `-18 dBFS` | `-20 dB` | Nối không đứt sang `BGM-11` lúc `8:21` |
| `8:21 - 8:46` | `SEQ-07` (`B23` — Selected Sources & End Screen) | **`BGM-11`** (`BGM-11_reflective-end.mp3`, **đã có trong kho**) | — (`có sẵn`) | Hợp âm mở điềm tĩnh dưới `10 s` nguồn + `15 s` màn kết YouTube (`0` giọng đọc) | `-18 dBFS` -> fade | `N/A` | Fade out mượt `3.5 s` cuối về `-inf` lúc `8:46` |

### Lớp 3: Âm thanh Môi trường & Room Tone (Ambience / Room Tone Bed)
<!-- REQUIRED: AMBIENCE_TABLE -->
| Khung thời gian | Không gian âm thanh | Mã / Tệp âm thanh nguồn | Mức âm lượng | Vai trò kỹ thuật |
| :---: | :--- | :--- | :---: | :--- |
| `0:00 - 8:46` | Room tone nền tĩnh phòng lưu trữ | **`SFX-25`** (`SFX-25_room-tone-quiet.mp3`, `15.48 s` loop) | **`-36 dBFS`** | Nối sàn âm liên tục qua mọi cú cắt & `1.5 s` lặng `B17` (`0` khoảng câm số) |
| `6:45 - 7:56` | Không gian gió trời cao phi tác chiến | **`SFX-52`** *(cần tạo mới; Fallback tạm: `SFX-48`)* | **`-32 dBFS`** | L-cut từ đầu nòng pháo `S42` vươn lên trời mở rộng chiều sâu *War in the Sky* (`0` tiếng động cơ/cánh quạt giả) |

### Lớp 4: Danh mục Hiệu ứng Âm thanh Điểm xuyết (SFX Cues — Kiểm bằng `check_stock.py`)
<!-- REQUIRED: SFX_TABLE -->
| Thời điểm | Khớp Shot (`Sxx`) | Mã & Tên hiệu ứng (`SFX-nn`) | Tệp nguồn / Spec trong kho | Chức năng và nguồn gốc |
| :---: | :---: | :--- | :--- | :--- |
| `0:00–0:15` | `S01, S02, S03` | **`SFX-51`** *(cần tạo mới; Fallback: `SFX-04`)* + **`SFX-12`** | Spec mới (tạo mới: tiếng gạt ống kính máy ảnh/chiếu slide lưu trữ) + `SFX-12_hit-low.mp3` | Cắt nhịp kinetic `S01->S02->S03` theo hình khối & chốt tựa `editorial-title` bằng cú trầm `SFX-12` (`-22 dB`) |
| `0:55` | `S09` | **`SFX-28`** (`paper_rustle`) | `SFX-28_paper-rustle.mp3` (`-26 dB`) | Một nhịp chạm giấy hồ sơ khi hiện bằng chứng `21 / 30` (điều trần 1967) |
| `2:03` | `S15` | **`SFX-04`** (`tick`) | `SFX-04_tick-card.mp3` (`-24 dB`) | Điểm bật tên dí dỏm `M79` sau cú nhá báng gỗ *"hunting display"* |
| `2:40` | `S19` | **`SFX-48`** (`focus_breath`) | `SFX-48_focus-breath.mp3` (`-30 dB`) | Hơi không gian khi bức ảnh chiến trường hỗn độn `VA-50` phá nhịp *Field Guide* |
| `3:42–4:05` | `S25, S26` | **`SFX-51`** *(cần tạo mới; Fallback: `SFX-04`)* + **`SFX-28`** | Spec mới + `SFX-28_paper-rustle.mp3` | Tiếng đặt từng lớp hồ sơ vật lý `1941 -> Type 50 -> 1962 / MAT-49` lên bàn lưu trữ |
| `4:10` | `S28` | **`SFX-28`** (`paper_rustle`) + **`SFX-48`** | Có sẵn trong kho | Đưa trang báo cáo `DIA DST-1110H-394-76` vào vùng rọi `Spotlight` |
| `5:59` | `S39` | **`SFX-48`** (`focus_breath`) + `Khoảng lặng` | `SFX-48_focus-breath.mp3` (`-30 dB`) + `SFX-25` | Khoảnh khắc tĩnh `1.5 s` mở ảnh `Biên Hòa 1969` (`VA-23`) |
| `8:21` | `S53` | **`SFX-05`** (`card`) | `SFX-05_card-close.mp3` (`-22 dB`) | Chạm hợp âm kết mở bảng `Selected Sources` |

### 2b. Danh mục Âm thanh Cần Tạo Mới (`Sounds to Create` — Theo D-100 / D-039)
*(Giữ trọn đường dẫn dự phòng từ kho cũ để không chặn Tầng 6–7; Owner tạo `6` tệp dưới đây bằng AI trước khi ghép Tầng 8 để đạt trọn chất **Historical Adventure & Discovery** theo `Director Review`)*:

| Mã dự kiến | Shot (`Sxx`) | Độ dài | Thông số & Prompt đầy đủ để tạo mới (Copy & Paste theo `D-100`) | Fallback tạm trong kho | Trạng thái |
| :--- | :---: | :---: | :--- | :--- | :---: |
| **`BGM-23`** | `S01–S14`, `S51–S52` | `90–120 s` (loopable) | **96 BPM · Curious Historical Adventure:** `Warm cinematic historical discovery score, rhythmic acoustic pizzicato strings and light marimba pulse, gentle nylon guitar arpeggio, curious upbeat intellectual momentum, subtle warm cello counter-melody, museum exploration energy, no heavy battle drums, no brass fanfare, no vocals, loopable` | `BGM-21a` | 🟡 Cần tạo mới *(có fallback)* |
| **`BGM-24`** | `S15–S20`, `S23–S29` | `90 s` (loopable) | **102 BPM · Light Wit & Archival Detective Groove:** `Clever playful historical documentary underscore, light wooden pizzicato cello, witty understated bassoon and acoustic pluck groove, curious detective investigation rhythm for archival mystery, restrained dry organic acoustics, zero drums, no cartoon stingers, no vocals, loopable` | `BGM-04` / `BGM-03` | 🟡 Cần tạo mới *(có fallback)* |
| **`BGM-25`** | `S30–S42` | `120 s` (loopable) | **72 BPM · Industrial Weight & Calm Tension:** `Architectural documentary score evoking heavy industrial steel and scale without aggression, low bowed contrabass pulse, muted warm low brass swells, subtle sparse piano notes, measured dignified restraint, fades cleanly to solo soft piano reflection, no battle percussion, no heroic triumph, no vocals, loopable` | `BGM-19` (`take2`) | 🟡 Cần tạo mới *(có fallback)* |
| **`BGM-26`** | `S43–S50` | `75 s` (builds tail) | **84 BPM · Airborne Wonder & Horizon Expansion:** `Expansive atmospheric documentary soundtrack lifting upward into open sky, luminous high string harmonics, warm distant French horn sustain, soft shimmering acoustic textures expanding gracefully in the final 10 seconds with wonder and breadth, non-triumphal, no jet sounds, no explosions, no vocals` | `BGM-05` | 🟡 Cần tạo mới *(có fallback)* |
| **`SFX-51`** | `S01–S03`, `S25–S26` | `1.0 s` | **Tactile Archival Shutter / File Snap:** `Clean crisp vintage medium-format museum camera shutter and soft cardboard archival mount snap in a quiet room, subtle tactile documentary transition cut sound, dry acoustic, not metallic weapon click` | `SFX-04` | 🟡 Cần tạo mới *(có fallback)* |
| **`SFX-52`** | `S42–S50` | `15 s` (loopable) | **High Open Horizon Air Swell:** `Soft clean high-altitude open wind air breath and subtle museum gallery horizon atmosphere, peaceful wide sky feeling, smooth and understated, zero helicopter rotor sound, zero voices` | `SFX-48` | 🟡 Cần tạo mới *(có fallback)* |

---

## 3. Chuẩn Kỹ thuật Trộn Âm Xuất bản (Mastering Specifications — `RULE-06-AUDIO-STANDARD`)

<!-- REQUIRED: MASTERING_SPECS_TABLE -->
| Kênh | Kế hoạch và đơn vị | Kiểm tra cần làm | Kết quả đo / nghe hiện có |
| :--- | :--- | :--- | :--- |
| Giọng đọc (`VO`) | Đích **`-14.2 LUFS`** (`±1.0 LU`), `Peak <= -1.5 dBTP`, giữ nguyên `94/94` tệp `D-212` tốc độ thật | Nghe kiểm `1x` toàn tập với nhạc mới ở 🔴 `HG-2` trước Tầng 8 | Đã kiểm sạch `94/94` (`433.28 s`, avg `-24.7 LUFS`, `0` lỗi giải mã) |
| Nhạc & Hiệu ứng (`BGM/SFX`) | `BGM-23..26` *(cần tạo mới)* & `BGM-10/11` lùi `-19` đến `-26 dB` dưới VO; cầu `B21` `-15 dBFS`; `SFX-25 -36 dBFS` | So sánh tương phản giữa **tò mò (`B01/B06/B10`) -> nghiêm (`B09`) -> con người (`B17`) -> bầu trời (`B21`)** | Kho fallback đạt chuẩn `check_stock`; danh mục tạo mới ghi đủ ở §2b |
| Tổng thể xuất bản | **`-14.0 LUFS (±1.0 LUFS)`** (`pack.json`: `-14.2 LUFS`), **`True Peak <= -1.0 dBTP`** (`-2.0 dBTP`) | Tầng 8 đo qua `video-sound` + `ffmpeg ebur128` + Owner nghe loa điện thoại 🔴 `HG-3` | Preview thử nghiệm `B10–B13` đạt stereo **`-14.6 LUFS / -1.6 dBFS TP`** |
