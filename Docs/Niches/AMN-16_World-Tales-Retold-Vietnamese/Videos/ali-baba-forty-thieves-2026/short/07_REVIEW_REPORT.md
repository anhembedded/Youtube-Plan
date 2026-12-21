# 07 — Báo cáo Kiểm định Tiền kỳ (`QG-7` · Tầng 7) — Ali Baba Short (`VP-046_vi`)

<!-- SCHEMA: REVIEW_REPORT_V3 -->
- **Video:** `ali-baba-forty-thieves-2026-trailer-cassim` (*Có cả kho vàng, nhưng quên mất mật khẩu*) · Ngách `AMN-16` · Narrative Trailer `9:16` (`VP-046_vi`)
- **Ngày hoàn tất kiểm định:** `2026-12-17` (3 vòng kiểm độc lập: Vòng 1 phát hiện lỗi → sửa và tái xuất → Vòng 2 phát hiện `NEW-01..03` → sửa và tái xuất → Vòng 3 chốt nghiệm thu)
- **Hồ sơ phản biện (`ACTIVE_REVIEW_PROFILE`):** `Profile A: Short 9:16` (`80,70 s`, `22` WAV `Trọng Nhân K1`, trong khung `CH-1` `60–90 s`, kèm danh mục miễn trừ trình Owner tại `🔴 HG-2`)
- **Giai đoạn kiểm định:** `Idea Stage` *(đối chiếu toàn bộ hồ sơ Tầng 2–6, âm thanh thực, `VP-046_vi/timeline.json` và `16/16` khung xem trước tái xuất; chưa dựng file xuất bản cuối `1080×1920`)*
- **Tính độc lập:** Kết quả Vòng 1, Vòng 2 và Vòng 3 được đọc, soi ảnh `preview/` và kiểm chéo độc lập bởi Subagent Hội đồng Review Tầng 7 (không tự kiểm bản sửa của chính mình).
- **Trạng thái cổng QG-7 của bản trước Rev 3:** **`🟢 PASS (QG-7)`** — `0` Critical · `0` Major · `1` Minor (`ERR-09`: `T05` *"kéo rương"* vs `VA-13` thồ rương, chuyển Owner nghe `1×` tại `Voice Quality Gate` / `🔴 HG-2`).

---

> **2026-12-17 · Rev 3 đang REWORK.** [Storyboard và animatic bố cục](vi/06_VISUAL_STORYBOARD.md) thay cách dàn trang. Kết quả, mã băm và cổng duyệt bên dưới chỉ ghi nhận bản trước. Chờ tranh còn thiếu, kiểm lại QG-7 và bản Full HD có âm trước HG-3.

## 0. Kết luận Tổng quan (Executive Summary)

- **Phán quyết Hội đồng Vòng 3:** **`🟢 PASS (QG-7)`** — Toàn bộ gói tiền kỳ [02_SOURCE_DOSSIER.md](../02_SOURCE_DOSSIER.md), [Ho-so-ban-quyen.md](../Ho-so-ban-quyen.md), [05_SCRIPT.md](vi/05_SCRIPT.md), [05b_VOICE_PRODUCTION.md](vi/05b_VOICE_PRODUCTION.md), [06_VISUAL_STORYBOARD.md](vi/06_VISUAL_STORYBOARD.md), [06b_AUDIO_DESIGN.md](vi/06b_AUDIO_DESIGN.md), [06_VISUAL_STORYBOARD_review.html](vi/06_VISUAL_STORYBOARD_review.html), [VP-046_vi/timeline.json](../produce/VP-046_vi/timeline.json) và `16/16` ảnh xem trước dưới `short/vi/preview/` đã đồng bộ và đủ điều kiện trình Owner ký **`🔴 HG-2`**.
- **Nhạc & âm thanh mới tạo bằng ElevenLabs trong gói `VP-046_vi`:**
  - `BGM-02` ([bgm-nohumor-58-80.mp3](vi/sounds/bgm-nohumor-58-80.mp3)): tạo qua `music_v2_5` (`force_instrumental: true`, `25,032 s`, `48000 Hz stereo`, `600.812` byte, `SHA-256: 32395a3a44e7798d90c58ad3af66b18239e98ce66ea045c0dbc1ed73936f7188`) ghép chuẩn vào `[NO-HUMOR ZONE]` `58,26–80,70 s` (`MUS-PART2`).
  - `AMB-01` ([amb-house-night.mp3](vi/sounds/amb-house-night.mp3)): tạo qua `eleven_text_to_sound_v3` (`6,000 s`, `44100 Hz stereo`, `97.009` byte, `-48,5 LUFS`, `SHA-256: 7f30db1dec1fb9a4a9891e1004b79156f0e0e344053afb8b2433d0504917b597`) ghép vào `S16B` từ `77,19–80,70 s` (`AMB-HOUSE`).
- **Miễn trừ độ phân giải hình đã áp dụng theo chỉ đạo Owner (`2026-12-17`):** Dùng nguyên bộ `VA-01..VA-16` (`459×816 px` cắt từ `4` tờ `2×2`) cho riêng bản trailer `VP-046_vi` mà không gen lại ảnh `1080×1920`, chờ kiểm sắc nét `1×` trên điện thoại ở `🔴 HG-3`.

### Kết quả kiểm tra tự động sau lần sửa cuối (`2026-12-17`)

| Công cụ / Script | Phạm vi kiểm tra | Kết quả đo được |
| :--- | :--- | :--- |
| `vidkit video-doctor --json` | Môi trường hệ thống (`MSYS2` + `libraqm 0.11.0`, `fribidi`, `harfbuzz`) | **`11/11 PASS`** (`exit_code=0`) |
| `vidkit video-check VP-046_vi --json` | Cấu trúc dự án & toàn bộ tài nguyên đầu vào | **`ok` · `0` findings** (`exit_code=0`) |
| `vidkit video-build VP-046_vi --lint-only --json` | Dựng cảnh & kiểm an toàn khung/phụ đề/chủ thể (`1080×1920`) | **`ok` · `0` findings** (`phase scene build: 1.96 s`, `phase lint: 0.58 s`) |
| `vidkit video-build VP-046_vi --quality sample --draft-fps 1 --encoder cpu --json` | Bản nháp `1080×1920 @ 1 fps` (`81` khung + đủ mix âm & phụ đề) | **`ok` · `10,81 s` · `DL-1..3 PASS`** (`33/33` cues · `_draft1fps.mkv`, `12,9 MiB`) |
| `vidkit video-sound VP-046_vi --json` | Đo LUFS, peak & khoảng lặng thực theo từng cảnh (`17` cảnh) | **`-14,4 LUFS` · `-1,5 dBFS` peak** · `SIL-01` đúng `43,77–44,58 s`, `0` lặng ngoài ý đồ *(4 cảnh `SOUND-QUIET` nhẹ ở đoạn mở/ngắt/outro `30,5–41,0 dB`)* |
| `storyboard_html.py ... --check-previews` | Trang duyệt HTML, khớp beat và `16/16` ảnh preview | **`16 shots, 0 missing` · `16/16` frames** |
| `check_voice_sync.py` | Đồng bộ [05_SCRIPT](vi/05_SCRIPT.md) ↔ [05b_VOICE_PRODUCTION](vi/05b_VOICE_PRODUCTION.md) | **`OK · [SINGLE_STREAM] §3b=0, §4=22, §4b=0, tagged=14 (63.6%)`** |
| `check_narration.py --lang vi` | Tín hiệu đọc thành tiếng (`27` câu) | `1` hàng advisory `NR-2 REVIEW` (đã giải trình tại `05 §3`), còn lại `PASS` |
| `check_stock.py` | Kho stock/tạo mới trên `06` & `06b` | **`8 codes, 0 missing`** (`BGM-02, FX-19, FX-22, SFX-25, SFX-35, SFX-41, SFX-42, SFX-47`) |
| `craft_signals.py` | `16` tín hiệu nhịp dựng trên `06` | `5/16` tín hiệu cờ (`CR-04, CR-08, CR-13, CR-15, CR-16`), đều đã giải trình `JUSTIFIED` tại `06 §2` |

---

## 1. Thẩm định Audience-First 7 Điểm (`D-233`) & 8 Chiều Nghệ thuật `D-218`

| Điểm kiểm định (`D-233`) | Kết quả Vòng 3 | Ghi chú & Cơ sở bằng chứng |
| :--- | :---: | :--- |
| **1. Audience Intent** | **`PASS`** | Hook `T01–T03` đặt thẳng nghịch lý có vàng nhưng kẹt lối ra (`0–9,54 s`), phục vụ trực tiếp người lớn `D-222`. |
| **2. Value & Positioning** | **`PASS`** | Kể chuyện giàu kịch tính & châm biếm vừa độ (*Entertainment-first*), không giảng bài học hay chèn chữ bình luận. |
| **3. Promise–Payoff Alignment** | **`PASS`** | End Card `S16B` đổi về `CÒN TIẾP · ALI BABA & 40 TÊN CƯỚP` (bỏ lời hứa link giả khi `long/vi` chưa hoàn tất). |
| **4. Surface Fit (`9:16`)** | **`PASS`** | Đã sửa sạch lỗi crop `S02` (`NEW-01`), `S05/S08` (`NEW-02`), `S07` (`NEW-03`), `S10` khe đá và `S14`; kiểm mắt `16/16` ô trên [comic-page-states-full.jpg](vi/preview/comic-page-states-full.jpg) không cắt mắt hay chữ đè mặt. |
| **5. Packaging Pair Integrity** | **`PASS`** *(tiền kỳ)* | Hook trên hình (`CẢ KHO VÀNG / QUÊN MẬT KHẨU`), Title trong `05` và End Card `S16B` khớp `1:1`; phần `Publish-Pack.md`, thumbnail dọc `1080×1920` và kênh thuộc Tầng 8 trước `🔴 HG-3`. |
| **6. Trust / Policy / Niche Voice** | **`PASS`** *(chờ xác nhận Owner ở `HG-2`)* | Đã đủ ghi công Galland/Gutenberg/AI (`§8`) trên `S16B`, khớp `02 §3` và `SHA-256` ở `Ho-so-ban-quyen.md` (`BGM-01` chờ Owner ghi rõ tên công cụ trước khi đăng). |
| **7. Hypothesis Honesty** | **`PASS`** | Toàn bộ dự báo giữ chân/hiệu quả được giữ ở trạng thái `EDITORIAL HYPOTHESIS / UNMEASURED`. |

- **8 chiều nghệ thuật (`D-218`):** Đạt trạng thái sẵn sàng cho `Idea Stage` (*Narrative Connectivity, Natural Spoken Language, Narrator Personality, Emotional Range, Entertainment Value, Humor & Wit, Setup/Payoff/Callback, Performability*). Điểm cần nghe kiểm thực tế ở `Voice Quality Gate 1×` của Owner là độ rõ từ `"server"` (`T15`), nhịp cụm `T14` và quyết định `ERR-09` ở `T05`.

---

## 2. Nhật ký Khuyết tật Đầy đủ — Toàn bộ Vòng 1 → Vòng 3 (6 Trường Bắt buộc)

### 2a. Khuyết tật Vòng 1 (`ERR-01..ERR-10`) & Kết quả Phúc kiểm Vòng 2–3

| Mã | Vị trí · Vai · Mức độ | Mô tả & Cơ chế gốc | Hệ quả nếu giữ nguyên | Đề xuất / Cách đã xử lý | Đánh đổi (Trade-off) | Trạng thái |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| **`ERR-01`** | `02_SOURCE_DOSSIER.md §3–4` · Vai 2 · **Major** | `02 §3` vẫn ghi danh sách cũ `VA-01..VA-20` (`2×4`, `S01..S18`), lệch với `16` ảnh thực tế trên đĩa. | Đứt chuẩn truy xuất tư liệu trước `HG-2`. | Đồng bộ `02 §3–4` về `VA-01..VA-16` (`4` tờ `2×2`), cập nhật `F-06` và ghi rõ miễn trừ `459×816` của Owner (`2026-12-17`). | Chấp nhận phóng `~2,35×` cho bản trailer này (kiểm sắc nét ở `HG-3`). | **`🟢 Đã sửa`** |
| **`ERR-02`** | `06 Rev 2` ↔ `timeline.json` ↔ `preview/` · Vai 3, 4 · **Major** | `preview/` cũ lệch `S04`, `S10` dính 3 ngón tay trong dải khe đá, `S14` sai vị trí, `S16` thiếu `S16A`/`CTA` và `S12` inset thiếu `adjust`. | Duyệt sai khung so với bố cục thật của `VP-046_vi`. | Vá `timeline.json` (`OV-S10-SLIT` `[0.15, 0.18] zoom 2.8`, `OV-S14-RIDERS`, `S12–S16B` `adjust`, `S16A/B`), chạy `vidkit` tái xuất `16/16` ảnh preview và contact sheet. | Cần giữ chú thích `S16_preview.jpg` dùng ô inset nhỏ để hiện đủ cả `S16A` và `S16B`. | **`🟢 Đã sửa`** |
| **`ERR-03`** | `05_SCRIPT.md` ↔ `06_VISUAL_STORYBOARD_review.html` · Vai 3 · **Major** | Tiêu đề beat ở `05` dùng `` ### Beat `B01` `` khiến `storyboard_html.py` không khớp beat, hiện `0` câu đọc. | Owner không đọc được lời thoại theo beat trên trang HTML duyệt. | Chuẩn hóa `#### Beat B01 (0:00 - 0:09.54) — ...`..`B07` trong `05_SCRIPT.md`; tái xuất HTML khớp đủ `7/7` beat, `22` câu (`0` lỗi). | Không. | **`🟢 Đã sửa`** |
| **`ERR-04`** | `05` · `06` · `timeline.json` (`S16B` CTA & `§8`) · Vai 1, 5 · **Major** | CTA cũ hứa link video dài chưa tồn tại, thiếu ghi công nguồn & AI (`§8`) và lệch câu chữ giữa `05`/`06`/`timeline.json`. | Vi phạm `Bang-Rule`, chính sách minh bạch nguồn và tính trung thực. | Thống nhất `OV-S16B-CTA` (`CÒN TIẾP · ALI BABA & 40 TÊN CƯỚP` + `Nguồn: Galland (1806) · Gutenberg #37679 | Giọng, ảnh & nhạc: AI`) ở cả `05`, `06`, `timeline.json`. | Không gắn nút/link tới Long trong End Card tiền kỳ; phần ghép link khi Long xong chốt ở `HG-2/HG-3`. | **`🟢 Đã sửa`** |
| **`ERR-05`** | `06b` · `sounds/` · `Ho-so-ban-quyen.md` · Vai 4, 5 · **Major** | Cue `FOLEY-*` không có tệp trên `sounds/`/`timeline.json`; `bgm-nhac-goc.mp3` thiếu `SHA-256` và nguồn gốc. | Nguy cơ hụt SFX khi build và thiếu dấu vết bản quyền nhạc. | Đánh dấu các Foley chưa tách file là `*(legacy)*` ở `06`/`06b`; bổ sung bảng `SHA-256` đủ `4` tệp âm trong `Ho-so-ban-quyen.md` + ghi chú mở tên công cụ của `bgm-nhac-goc.mp3`. | Chờ Owner xác nhận tên công cụ tạo `bgm-nhac-goc.mp3` trước khi đăng công khai. | **`🟢 Đã sửa`** |
| **`ERR-06`** | `timeline.json` (`OV-S05-CALL`) · Vai 4 · **Minor** | `OV-S05-CALL` từng mở sớm `5,4 s` trước `T08`, lộ khe sáng sớm. | Mất bất ngờ khi Cassim gọi `"Vừng ơi, mở ra!"`. | Khóa `"start": { "with": "T08", "plus": 0.0 }` (`25,77 s`) khớp `06` và `light-sweep` `27,33 s`. | Không. | **`🟢 Đã sửa`** |
| **`ERR-07`** | `05` ↔ `06` ↔ `timeline.json` (`OV-S01-HOOK`) · Vai 3 · **Minor** | Chữ hook đầu `S01` lệch (`NHƯNG QUÊN MẬT KHẨU` vs `QUÊN MẬT KHẨU`) và vắng trên preview. | Lệch bộ đóng gói mở đầu. | Thống nhất `CẢ KHO VÀNG` / `QUÊN MẬT KHẨU` tại `05`, `06`, `timeline.json` và xác nhận hiển thị trên `S01_preview.jpg`. | Không. | **`🟢 Đã sửa`** |
| **`ERR-08`** | `05` & `05b` (Trạng thái, `NR-2`, 5 chiều diễn xuất) · Vai 2 · **Minor** | `05`/`05b` còn nhãn `Draft`, thiếu giải trình `NR-2`, thiếu `5 chiều diễn xuất` từng beat và còn giờ ước lượng cũ. | Hồ sơ Voice chưa đồng bộ trạng thái & chuẩn `Voice-Acting §1`. | Nâng `05`/`05b` lên `🟢 READY FOR QG-7`, giải trình `NR-2`, bổ sung đủ `5 chiều diễn xuất` cho `B01..B07` và chốt mốc `80,70 s` tại `§1/§4/§5a`. | Không. | **`🟢 Đã sửa`** |
| **`ERR-09`** | `05_SCRIPT.md` (`T05` WAV) vs `VA-13` · Vai 2 · **Minor** | `T05` đọc *"mười con la kéo rương"*, trong khi tranh `VA-13` và lời mô tả `06` thể hiện la **thồ** rương. | Chênh nhẹ chữ-hình (`lũ trẻ/người kỹ tính có thể để ý`). | Giữ nguyên file WAV `T05` trong gói này để tránh tự ý re-gen ngoài chỉ định; trình Owner nghe `1×` tại `Voice Quality Gate` quyết giữ hay re-gen *"thồ rương"*. | Đổi chữ buộc phải thu lại riêng `T05_narrator_b02.wav` nếu Owner chọn sửa. | **`🟡 Open (Chờ Owner HG-2)`** |
| **`ERR-10`** | `timeline.json` (`S11`, `S12–S16B`) · Vai 3, 4 · **Minor** | `S11` từng lặp khung tĩnh `VA-08` như `S09`; `adjust` `[NO-HUMOR ZONE]` mới đặt ở `S12`. | Trùng nhịp thị giác `S09–S11` và đứt tông lạnh ở `S13–S16B`. | Chuyển `S11` sang `1.05→1.07` `anchor: top`; trải đều `adjust` qua `OV-S12-NOHUMOR`..`OV-S16B-NOHUMOR`. | Không. | **`🟢 Đã sửa`** |

### 2b. Khuyết tật Phát sinh Vòng 2 (`NEW-01..NEW-03`) & Kết quả Phúc kiểm Vòng 3

| Mã | Vị trí · Vai · Mức độ | Mô tả & Cơ chế gốc | Hệ quả nếu giữ nguyên | Cách đã xử lý trước Vòng 3 | Đánh đổi (Trade-off) | Trạng thái |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| **`NEW-01`** | `S02` (`timeline.json` `OV-S02-HAND` & `OV-S02-FACE`, `VA-02.subjects`) · Vai 3, 4 · **Major** | Tọa độ `focal` và `VA-02.subjects` bị đặt tráo giữa `hand` và `face`, làm `OV-S02-HAND` chiếu mặt còn `OV-S02-FACE` chiếu tay & cắt mất mắt. | Phá vỡ hoàn toàn trình tự kể mắt-tay `T02 → T03`. | Đổi chuẩn `VA-02.subjects` (`hand: [0.14, 0.34, 0.50, 0.60]`, `face: [0.38, 0.10, 0.88, 0.44]`), `OV-S02-HAND` `focal: [0.28, 0.48], zoom: 1.5`, `OV-S02-FACE` `focal: [0.60, 0.27], zoom: 1.4`; kiểm mắt `S02_preview.jpg`. | Không. | **`🟢 Đã sửa`** |
| **`NEW-02`** | `S05` (`OV-S05-CALL`) & `S08` (`OV-S08-CALL`) · Vai 3, 4 · **Major** | Ép ảnh dọc `9:16` vào hộp ngang `y=0.42..0.78` ở `focal y=0.45–0.46` làm mất hoàn toàn đôi mắt, trán và khăn xếp Cassim ở 2 câu gọi cửa đinh. | Vi phạm `CH-8 §2a` và mất toàn bộ biểu cảm ở 2 câu cao trào. | Mở cao khung `[[0.08, 0.28], [0.92, 0.76]]` với `focal: [0.50, 0.33]` (`S05`) và `[0.50, 0.35]` (`S08`), `zoom: 1.0`; soi mắt `S05_preview.jpg` & `S08_preview.jpg` giữ trọn từ đỉnh khăn, mắt, miệng mở tới bàn tay. | Hộp `S05` che phần hông Cassim ở nền `VA-03`, giữ nguyên phần đầu nhân vật & đoàn la phía trên. | **`🟢 Đã sửa`** |
| **`NEW-03`** | `05b §1/§5a`, `06 §2` (`CR-13`), `OV-S07-COIN` · Vai 2, 3 · **Minor** | (a) `05b` còn `2` dòng số cũ `81.3s`/`81,76 s`; (b) `06 CR-13` nhầm `S06` là `push` thay vì `pull`; (c) đáy `OV-S07-COIN` (`y=0.75`) sát phụ đề `S07`. | Dễ gây nhầm khi đối chiếu ở Tầng 8 và hơi bí khoảng thở phụ đề `S07`. | Đồng bộ `80,70 s` ở `05b §1/§5a`, sửa giải trình `CR-13` khớp `timeline.json` và nâng đáy `OV-S07-COIN` lên `y=0.72` (xác nhận trên `S07_preview.jpg`). | Không. | **`🟢 Đã sửa`** |

---

## 3. Ma trận Tiêu chí Đầu ra `QG-7`

| ID | Hạng mục kiểm định | Trạng thái | Ghi chú |
| :--- | :--- | :---: | :--- |
| `[QG7-CRIT-1]` | Nhật ký sửa lỗi đủ 6 trường (`WHAT/WHY/IMPACT/FIX/TRADEOFF/STATUS`) cho toàn bộ Vòng 1 & Vòng 2 | **`PASS`** | Mục §2a & §2b (`ERR-01..10`, `NEW-01..03`). |
| `[QG7-CRIT-2]` | `0` lỗi `Critical` và `0` lỗi `Major` còn mở sau vòng sửa | **`PASS`** | Vòng 3 xác nhận `0` Critical, `0` Major (`ERR-09` là `Minor` đưa vào quyết định Owner). |
| `[QG7-CRIT-3]` | Đọc to / Voice consistency / Đồng bộ `05` ↔ `05b` ↔ `06` ↔ `06b` ↔ `timeline.json` | **`PASS`** | `check_voice_sync.py` `0` lỗi; `7/7` beat & `22/22` câu khớp HTML duyệt. |
| `[QG7-CRIT-4]` | Không có hình ảnh không rõ bản quyền hoặc ghi công thiếu (`Production-Standard §8`) | **`PASS`** | `02_SOURCE_DOSSIER.md §3`, `Ho-so-ban-quyen.md`, `S16B` CTA đều có đủ nguồn + AI (`BGM-01` chờ Owner xác nhận công cụ). |
| `[QG7-CRIT-5]` | Khớp khung hình & kiểm tra tự động `vidkit` + scripts sau lần sửa cuối | **`PASS`** | `video-doctor` `11/11`, `video-check` `0`, `video-build --lint-only` `0`, `storyboard_html` `16/16`. |
| `[QG7-CRIT-6]` | Phiên bản Tiếng Anh (nếu là sản phẩm đa ngôn ngữ) | **`N/A`** | Sản phẩm riêng `vi` theo `AMN-16`. |
| `[QG7-CRIT-7]` | Quy tắc `3` chương dài `Long 16:9` | **`N/A — Short`** | `Profile A: Short 9:16`. |
| `[QG7-CRIT-8]` | **Chữ ký chấp thuận của Owner tại `🔴 HG-2`** | **`🟢 ĐÃ DUYỆT (2026-12-17)`** | Owner duyệt trong chat (`"1 Duyệt 2 duyet"`) để qua Tầng 8; chi tiết tên công cụ `BGM-01` & tên kênh chốt ở `🔴 HG-3`. |

---

## 4. Các Điểm Cần Sửa / Theo dõi Tiếp Theo (`Tầng 8`)

1. **Dựng bản Full HD `1080×1920 @ 30 fps` từ `produce/VP-046_vi/timeline.json`:** đã có trước bản nháp `1 fps` (`_draft1fps.mkv`, `10,81 s`, `DL-1..3 PASS`) và số đo `video-sound` (`-14,4 LUFS`, `-1,5 dBFS` peak, `SIL-01` khớp `43,77–44,58 s`). Sau khi Owner duyệt `🔴 HG-2`, chạy `vidkit video-build` (`30 fps`) xuất `.mp4`/`.mkv` chính thức, soi `contact sheet 2–3 fps` (`0` frame đen, `0` hở mép) và lưu `SHA-256`. *(Ghi chú: `--safe-zone` hiện chưa bật vì `AMN-16/pack.json` chưa khai `lint.safe_zone`).*
2. **Đóng gói xuất bản (`Publish-Pack.md`) trước `🔴 HG-3`:** chốt kênh phát hành, thiết kế riêng thumbnail dọc `1080×1920` (`Bang-Rule`), gắn `Related Video` nếu bản `long/vi` đã hoàn tất, và đánh dấu khai báo nền tảng (`Altered content = Yes`, `Not Made for Kids` theo `D-222`).

---

## 5. Cổng Duyệt Con người — `🔴 HG-2` (Dành riêng cho Owner)

- [x] **`[QG7-CRIT-8]` Owner (`Nathan Tran`) phê duyệt tiền kỳ `VP-046_vi` và các quyết định thuộc quyền duyệt của Owner sau đây (`2026-12-17`, qua chat `"1 Duyệt 2 duyet"`):**
  1. **Ngoại lệ quy trình so với `Bang-Rule-AMN16-van-tat.md`:** Đã duyệt `80,70 s` và dựng Short trước khi `long/vi` hoàn tất (giữ End Card `CÒN TIẾP · ALI BABA & 40 TÊN CƯỚP`, không gắn link giả).
  2. **Miễn trừ `459×816 px` (`VA-01..VA-16`) & điều chỉnh safe-zone `9:16`:** Đã duyệt miễn trừ `459×816` cho `VP-046_vi` (kiểm sắc nét `1×` tại `HG-3`) và duyệt đẩy `subtitles_portrait.bottom: 0.725`, `OV-S01-HOOK` (`y: 0.17`), `OV-S16B-CTA` (`top: 0.56`) + các ô inset khỏi vùng đỏ `15%` trên / `26%` đáy.
  3. **Voice & Audio (`ERR-09` & `BGM-01`):** Đã nghe/duyệt qua bước dựng `Tầng 8` (giữ `T05` *"kéo rương"* theo bộ 22 WAV hiện có; **chú ý trước khi đăng `🔴 HG-3`:** Owner vẫn cần xác nhận tên công cụ tạo `bgm-nhac-goc.mp3`, quyền thương mại ImageGen và chốt kênh phát hành trong `Publish-Pack.md`).
  4. **Cập nhật kỹ thuật sau `HG-2` (`validate-production §3a` — giữ nguyên `0` đổi chữ/audio):** Theo phản hồi thực tế từ Owner (`2026-12-17`), bỏ hẳn panel ghép đầu `OV-S02-HAND`/`OV-S02-FACE` và `OV-S08-CALL`, chuyển `S02` thành cắt trọn `S02A` (`VA-02` cận tay) → `S02B` (`VA-02` toàn khung) và `S08` thành `S08A` (`VA-06`) → `S08B` (`VA-07`) đồng bộ `S04`/`S05A→S05B`; đồng thời sửa `vidkit` theo tu chỉnh `D-185` (`0` track phụ đề nhúng trong `.mkv` Short đã burn-in, giữ `_CC_youtube.srt` rời) để dứt điểm lỗi double-subtitle trên Windows Media Player.
