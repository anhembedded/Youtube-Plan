# 05b — Hồ sơ Sản xuất Giọng đọc (Voice Production Dossier)
<!-- LAYOUT: SECTIONS — không dùng bảng Markdown; dùng tiểu mục `###` và gạch đầu dòng (D-237, tables_to_sections.py) -->

- **Video:** {{VIDEO_TITLE}} (`{{VIDEO_SLUG}}`)
- **Định dạng:** {{FORMAT}} (Bản dài 16:9 / Bản ngắn 9:16)
- **Ngôn ngữ:** {{LANG}} (Tiếng Anh / Tiếng Việt)
- **Ngách:** {{NICHE_NAME}}
- **Ngày lập:** {{DATE}}
- **Trạng thái:** 🟡 Draft / 🟢 Pass
- **Phiên bản kịch bản đối chiếu:** [Phiên bản `05_SCRIPT.md` đã dùng để chuẩn bị lời đọc]

---

## 1. Phương án & Cấu hình Giọng đọc (Voice Settings & Delivery)

### Phương án Giọng đọc:
- [ ] Giọng đọc AI (Theo nhà cung cấp đã được duyệt trong danh mục công cụ của dự án).
- [ ] Giọng đọc người thật / Owner tự thu (theo quyết định D-127).

### Thông số Kỹ thuật Đề xuất cho AI Voice (ElevenLabs / Công cụ đã duyệt):

<!-- Trường: Thông số · Giá trị cấu hình (hoặc Đề xuất chờ duyệt) · Tác dụng cảm xúc & Ghi chú kỹ thuật -->
#### Định danh giọng (Voice Name / ID)
- **Giá trị cấu hình:** `[Tên giọng · voice_id]` *(hoặc `Đề xuất chờ duyệt` nếu chưa khóa)*
- **Tác dụng cảm xúc & Ghi chú kỹ thuật:** [Giọng kể đã duyệt; ghi kèm Flow/take tham chiếu nếu đã audition]

#### Engine / Model & Ngôn ngữ
- **Giá trị cấu hình:** `Eleven v4` (xác nhận `model_id` thực từ tài liệu/API trước khi gọi; **không** dùng `<break>` SSML; Audio Tags trong `§4` là chỉ đạo diễn xuất tự nhiên tùy chọn — cho phép không tag, tag đầu câu, tag giữa câu, tag nhiều từ/dấu phẩy; **không** đặt quota tag hay allowlist cứng thiếu căn cứ)
- **Tác dụng cảm xúc & Ghi chú kỹ thuật:** Phân tách `§3b` sạch `0` tag (`D-212`) với `§4` từng câu/nhịp ngắn; tách riêng VO tags với SFX/ambience/BGM của `06b_AUDIO_DESIGN.md`

#### Nhịp đọc tham chiếu (WPM) & Tham số Legacy
- **Giá trị cấu hình:** `[~148 WPM]` (`Long 16:9`) / `[~165 WPM]` (`Short 9:16`, chỉ để ước tính kế hoạch — **thời lượng thực lấy từ audio đã gen**)
- **Tác dụng cảm xúc & Ghi chú kỹ thuật:** **Model-aware:** không mặc định truyền `Speed`, `Style`, hay `Speaker Boost` từ model cũ sang `Eleven v4` khi chưa xác nhận hỗ trợ

#### Stability / Similarity
- **Giá trị cấu hình:** `Stability [xác nhận theo model/preset Owner duyệt]` · `Similarity [xác nhận theo model/preset Owner duyệt]`
- **Tác dụng cảm xúc & Ghi chú kỹ thuật:** Giữ ổn định âm sắc giữa các tệp lẻ `D-212`; review mạch diễn xuất theo cụm `3–6` câu liên tục

#### Phương thức sinh audio (`MCP` vs. `Python REST API`)
- **Giá trị cấu hình:** `Scratch A/B (≤ 10 take): MCP creative_generate_speech` · `Full batch (> 10 câu): Python REST API + Request Stitching (.github/scripts/gen_elevenlabs_tts.py)`
- **Tác dụng cảm xúc & Ghi chú kỹ thuật:** MCP không hỗ trợ `previous_text`/`next_text`; full batch bắt buộc chạy `--dry-run` trước, chỉ truyền `--execute` sau khi Owner duyệt chi credit (`Tier C`), xuất `manifest.json` + `durations.json`. Với **TTS tiếng Việt (`eleven_v4`)**: không dùng IPA nội tuyến `"/.../"` (`"/pa.ʁi/"` lỗi `2026-12-22`); **từ tiếng Anh / ngoại ngữ / viết tắt luôn dùng phiên âm tiếng Việt** (vd: `CV` → `xi-vi`, `Paris` → `Pa-ri`, `vest` → `vét`), ghi dạng chữ gốc cho phụ đề tại `§2`.

#### Chuẩn xuất & Âm lượng
- **Giá trị cấu hình:** `44.1 kHz+` WAV/MP3 mono · `0` lỗi giải mã · master `-14 LUFS` ở Tầng 8
- **Tác dụng cảm xúc & Ghi chú kỹ thuật:** Đủ dải động cho mix nhạc nền và tránh méo tiếng

#### Sắc thái biểu cảm
- **Giá trị cấu hình:** [Theo Blueprint & tính chất tập]
- **Tác dụng cảm xúc & Ghi chú kỹ thuật:** [Tác dụng mong muốn, ranh giới tránh kịch tính quá đà]

#### Xử lý âm thanh thô
- **Giá trị cấu hình:** Lọc ồn, De-ess, EQ cắt trầm `<80Hz`, đích `-14.0 LUFS (±1.0)`
- **Tác dụng cảm xúc & Ghi chú kỹ thuật:** Đảm bảo âm thanh sạch trước khi đưa vào bộ trộn

### 1b. Bản Mô tả Đạo diễn Giọng & Bối cảnh Âm thanh (`AI Voice & Audio Direction Brief`)
*(Viết riêng theo đặc thù của từng tập để AI / người thu hiểu đúng vai kể, nhịp đổi tông và ranh giới âm thanh — không sao chép mẫu từ tập khác; không đưa khối này vào văn bản TTS):*
> `[Mô tả ngắn gọn 4–6 dòng bằng ngôn ngữ sản xuất về persona, tốc độ, các bước chuyển sắc thái chính (mở / khám phá / trầm nghiêm / kết) và những điều tuyệt đối tránh.]`

---

## 2. Từ điển Phiên âm & Xử lý Phát âm (Pronunciation Glossary)

Rà tên, địa danh, số, mã và thuật ngữ dễ nhầm. Ghi cách đọc cho các trường hợp có rủi ro. Chỉ dùng cú pháp máy đã xác nhận hỗ trợ trong đúng model và ngôn ngữ. Kiểm trên âm thanh khi có bản thu.

<!-- Trường: Từ ngữ gốc · Dạng đọc TTS · Hướng dẫn đọc & `/IPA/` cho người · Lưu ý kiểm nghe (`§1` / `§3b` / Tầng 8) -->
### [Tên, số, mã hoặc thuật ngữ]
- **Dạng đọc TTS:** [Chữ đọc đã chuẩn hóa trong TTS]
- **Hướng dẫn đọc & `/IPA/` cho người:** [Cách đọc nhấn âm tiết + `/IPA/`]
- **Lưu ý kiểm nghe (`§1` / `§3b` / Tầng 8):** [Vị trí beat cần nghe lại khi có take]

---

## 3. Quy ước Điểm dừng, Nhịp thở & Chia lớp Timeline (`SRC-153`, [`GUIDE_VOICEOVER_WRITING.md` §4.3](../guides/GUIDE_VOICEOVER_WRITING.md))

- **Chuẩn gửi model đã cấu hình & Quy tắc Allowlist Tag:**
  - Kiểm diễn xuất tự động trước khi gen: `python .github/scripts/check_voice_acting.py <05b> --script <05>` (tầng `Common` tại [`GUIDE_VOICE_ACTING_QA.md`](../guides/GUIDE_VOICE_ACTING_QA.md); thêm `--profile <niche>` nếu ngách có profile riêng). Mẫu `Scratch A/B` bắt buộc **phủ đủ mọi nhóm tag thực dùng** (`VA-C07`, kiểm bằng `--audition-ids T01,T02,...` — không bỏ sót `laugh/reaction` hay `humor/wit` nếu tập có dùng), sau đó sàng bằng STT (`Scribe` hoặc Whisper local) rồi Owner nghe `1×`.
  - Nếu gen từng câu sạch (`D-212` `§3b`), giữ `100%` khối văn bản sạch `0` tag `[ ]`; chạy `.github/scripts/strip_voice_tags.py <file> --markdown --check --allow=""` và `.github/scripts/check_voice_sync.py <05b> --script <05>`.
  - Với kênh dùng Audio Tags (`Eleven v4`) ở `§4`, khai báo rõ chuỗi `--allow="..."` đã duyệt trong `03_STYLE_GUIDE.md` và chạy `python3 .github/scripts/check_voice_sync.py <05b> --script <05> --allow="<allowlist>"`.
  - Nếu bật Audio Tags (`Eleven v4`) cho các khối theo Beat ở mục `§4`: giữ **`§3b` (`T01..Tnn`) 100% chữ sạch làm baseline**, khai báo rõ danh sách `--allow="..."` ngay tại đây, **tuyệt đối không dùng** `<break>` SSML, `[pause x.xs]` hay `BANNED_TAGS` trong `strip_voice_tags.py` (`inhales deeply`, `sighs`, `annoyed`, `serious`, `firmly`, `quietly`, `whisper`, `whispers`, `whispering`, `softly`, `hushed` — không dùng thẻ thì thầm hoặc ra lệnh cứng trên giọng documentary; thay `[serious]`/`[quietly]`/`[firmly]` bằng `[sober]`, `[somber]`, `[solemnly]`, `[measured]`, `[conversational]`, `[reflective]` hoặc `[thoughtfully]`), và kiểm đối khớp `AA-22` sau khi bóc tag `[...]` so với `§3b` và `05_SCRIPT.md`. Lưu ý `1` ký tự tag = `1` credit trên `Eleven v4` (`D-006`), lỗi câu nào chỉ gen lại câu đó (`TR-11`).
  - Dấu phẩy `,` / gạch ngang `—`: Ngắt nhịp ngắn giữa các vế câu (`—` sắc hơn `,`; độ dài theo ngữ cảnh giọng, không phải đồng hồ giây cứng).
  - Dấu chấm `.`: Ngắt trọn câu trần thuật.
  - Dấu ba chấm `…` / xuống dòng đôi: Tăng độ ngân, tạo khoảng thở chuyển ý.
- **Chuẩn Khoảng lặng chính xác cho Tầng 8 (`video-retime`):** Khoảng lặng đo theo giây theo Bản đồ khoảng lặng đã duyệt ghi thành chú thích cho khâu dựng **ngoài** phần text TTS, tách chính xác bằng `vidkit video-retime` hoặc chia clip thu âm:
  - `[Ghi chú dựng — Khoảng lặng 1]: Chèn/giữ [X.Xs] sau Beat [Bnn].`

---

## 3b. Một tệp mỗi câu ngắn (`D-212` — Chữ sạch `0` tag)

- **Quy tắc chia từng câu ngắn bắt buộc:** Tách toàn bộ lời dẫn thành **từng câu ngắn độc lập** (khuyến nghị `<= 15–18` từ/câu với EN hoặc `1` ý trọn vẹn ngắn gọn với VI). Mỗi câu ngắn có một mã câu ổn định (`T01`, `T02`...) và xuất thành **một tệp âm thanh riêng** đặt tên theo mã đó (`T01_narrator_b01_01.mp3`), tuyệt đối **không** nhúng `[ ]` hay `<break>` vào bảng chữ sạch này, và **không gộp 2–3 câu hoặc câu dài nhiều mệnh đề vào chung một mã**.
- **Khoảng nghỉ đặt ngoài tệp:** Khoảng nghỉ giữa các câu **không** nhúng vào tệp: ghi bằng giây ở storyboard và đặt bằng `start` trên track `voice` của `timeline.json`. Video làm trước `D-212` giữ một tệp giọng liền (`D-211`).

<!-- PARSER_CONTRACT (check_voice_sync.py): mỗi câu là một tiểu mục có tiêu đề đúng dạng `### \`T01\`` (mã Tnn trong dấu huyền, không in đậm), theo sau là các gạch đầu dòng. Bắt buộc đúng nhãn `- **Lời:** <chữ sạch>` và `- **Tệp:** \`tên-tệp\``; các nhãn khác (Beat, Người nói, Chỉ dẫn sắc thái) tự do. Bảng cũ vẫn được đọc cho các video đã tạo. -->
<!-- Trường: Mã · Beat · Người nói · Lời · Tệp · Chỉ dẫn sắc thái (Delivery Cue) -->
### `T01`
- **Beat:** `B01`
- **Người nói:** Narrator
- **Lời:** <Câu ngắn 1 — đúng 1 ý độc lập, không gộp nhiều câu dài thành một khối.>
- **Tệp:** `T01_narrator_b01_01.mp3`
- **Chỉ dẫn sắc thái:** [Mở nhịp nhẹ, tò mò tự nhiên]

### `T02`
- **Beat:** `B01`
- **Người nói:** Narrator
- **Lời:** <Câu ngắn 2 — tách riêng câu kế tiếp để dễ căn nhịp và khoảng nghỉ.>
- **Tệp:** `T02_narrator_b01_02.mp3`
- **Chỉ dẫn sắc thái:** [Kể mạch lạc, giữ đúng nhấn chữ]

---

## 4. Khối TTS Từng Câu theo Beat — `Eleven v4` Audio Tags (`D-212` · `T01..Tnn` · `AA-22`)

*(Đúng **`1` câu ngắn = `1` khung `` ```text `` riêng** = `1` tệp `.mp3`/`.wav`, xếp dưới tiêu đề Beat để gen lẻ từng câu và căn khoảng nghỉ trên timeline; không nhúng tag vào bảng chữ sạch `§3b`, không dùng `<break>` hay tag ngoài allowlist; đặt `Chỉ dẫn giọng AI / Diễn xuất` và `Âm thanh nền đi kèm` ngay dưới tiêu đề Beat, ngoài khung text.)*

### `B01` (`0:00–0:25` · `[N]` từ · `~[X] s` @`[WPM]` WPM · `VO avail=[Y] s`)
- **Chỉ dẫn giọng AI / Diễn xuất:** [Mô tả sắc thái, nhịp nhấn và chỗ nghỉ đặc thù cho beat này; ghi rõ `[NO-HUMOR ZONE]` nếu áp dụng]
- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):** [Mô tả nhạc nền, texture/designed sound và điều cấm — VD: `0` tiếng động cơ/súng giả trên clip câm]

**`T01`** -> `T01_narrator_b01_01.mp3` *(`[curious: Chú thích sắc thái ngắn]`)*
```text
[curious] <Câu ngắn 1 — đúng 1 ý độc lập, không gộp nhiều câu dài thành một khối.>
```

**`T02`** -> `T02_narrator_b01_02.mp3` *(`[conversational: Chú thích sắc thái ngắn]`)*
```text
[conversational] <Câu ngắn 2 — tách riêng câu kế tiếp để dễ căn nhịp và khoảng nghỉ.>
```

### `Bnn` (`[t1–t2]` · `0` từ · `VO=N/A`, `[X] s` Beat không lời nếu có)
- **Chỉ dẫn:** Beat không lời (`VO=N/A`) dành cho bảng nguồn (`Selected Sources`) hoặc khoảng thở hình ảnh; không tạo tệp TTS.

## 5. Thời lượng & Trạng thái Nghe (`AA-23`)

<!-- Trường: Hạng mục · Kết quả / trạng thái · Minh chứng -->
### Thời lượng tính
- **Kết quả / trạng thái:** [Tạm tính theo `05` và `AA-23`]
- **Minh chứng:** [Phiên bản, số đơn vị, tốc độ và cửa sổ beat]

### Giọng thử
- **Kết quả / trạng thái:** [Chưa đo / số giây đo]
- **Minh chứng:** [Giọng, model, tệp và đoạn đo nếu có]

### Giọng đúng cấu hình
- **Kết quả / trạng thái:** [Chưa đo / số giây đo]
- **Minh chứng:** [Giọng, model, tệp và đoạn đo nếu có]

### Nghe kiểm tra
- **Kết quả / trạng thái:** [Chưa nghe / người nghe và kết quả]
- **Minh chứng:** [Tệp hoặc take đã nghe và các điểm về phát âm, độ rõ, nhịp, diễn xuất]

### Phần còn lại của mục

**Bàn giao phụ thuộc được phép:** [Hạng mục, tầng chịu trách nhiệm, kết quả cần xác minh và cách xử lý nếu không đạt. Giữ các cổng Owner hiện hành.]
