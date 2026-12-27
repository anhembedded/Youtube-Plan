# Cẩm nang Kiểm định Diễn xuất Giọng đọc & Audio Tags (`Common` vs `Niche`)

- **Phạm vi:** Dùng chung cho mọi ngách trong Hệ thống 8 Tầng (`QG-5`, `Voice Quality Gate`, `QG-7`, `QG-8`), đồng bộ với [`GUIDE_VOICEOVER_WRITING.md`](GUIDE_VOICEOVER_WRITING.md), [`D-212`](../../../Decisions/D-212_voice-split-per-line-for-all-niches.md) và [`D-218`](../../../Decisions/D-218_upgrade-layer-5-narrative-connectivity-expressive-scriptwriting-and-qg5.md).
- **Công cụ đi kèm:** [`.github/scripts/check_voice_acting.py`](../../../../.github/scripts/check_voice_acting.py) (chạy song song với [`check_voice_sync.py`](../../../../.github/scripts/check_voice_sync.py) và [`strip_voice_tags.py`](../../../../.github/scripts/strip_voice_tags.py)).
- **Ngày tổng hợp & kiểm nguồn:** `2026-12-22` (cập nhật docs `eleven_v4` & quy ước đa tag ngày `2026-12-27`).

---

## 1. Cơ sở Nghiên cứu Gốc (Tách bạch *Giới hạn Engine* vs. *Chính sách Dự án*)

### 1.1. Tài liệu chính thức ElevenLabs (`eleven_v4` Audio Tags)
*(Nguồn kiểm 2026-12-22 qua tìm kiếm `elevenlabs.io/docs`: best practices, Audio Tags, Request Stitching; đối chiếu [`.agents/rules/elevenlabs-audio.md`](../../../../.agents/rules/elevenlabs-audio.md).)*

| Hành vi / Tính năng | Sự thật từ tài liệu `eleven_v4` (Fact) | Chính sách dự án (Policy) |
| :--- | :--- | :--- |
| **Cú pháp Audio Tags `[ ]` & Đa tag giữa dòng** | Chỉ đạo ngôn ngữ tự nhiên trong ngoặc vuông; **có thể đặt nhiều tag trong 1 câu (mid-line shift)** và **ghép mô tả `[a, b]`** | Chỉ dùng **chỉ đạo diễn xuất giọng**; **cho phép nhiều tag/câu tại điểm đổi vế** và **tag ghép mô tả tiết chế** không dính `BANNED_TAGS` (Owner chốt `2026-12-27`). Khai tag ghép ở dòng riêng dưới `Audio Tags dùng:` để tránh `VA-C04` tách nhầm dấu `,` |
| **Thứ tự ưu tiên tác động (`Prompting Hierarchy`)** | Docs `eleven_v4` (`2026-12-27`): (1) **chất giọng gốc**, (2) **từ ngữ & dấu câu** (`…`, `—`, `!`, `-`), (3) **`stability` & Audio Tags** | Đạo diễn kiểm dấu câu/nhịp câu trước khi thêm tag; `stability` vùng biểu cảm `0.30–0.45` (mặc định kể chuyện `0.42`) |
| **Hiệu lực lan truyền (`Carry-forward`)** | Tag giữ sắc thái cho các từ/câu kế tiếp cho tới khi gặp tag mới | Với kiến trúc `1 câu = 1 file` (`D-212`), kiểm năng lượng theo **cụm `3–6` câu** liền nhau |
| **Neo giọng (`Voice Range`)** | Kết quả tag phụ thuộc dải giọng gốc; giọng mềm không hợp `[shouting]` | Phải thử `Scratch A/B` trên đúng `Voice ID` đã khóa trước khi gen hàng loạt |
| **Dừng/ngắt & SSML `<break>`** | `eleven_v4` **không** hỗ trợ `<break>` SSML legacy; dùng dấu câu (`—`, `…`) hoặc `[pause]`/`[long pause]` | Cấm cả `<break>` lẫn `[pause]`/`[nghỉ]` trong chữ TTS; khoảng nghỉ chính xác theo giây đặt ở `timeline.json` (`D-212`) |
| **Tag SFX (`[light rain]`, `[applause]`) & phản ứng (`[sighs]`, `[whispers]`)** | Engine `eleven_v4` **có** hỗ trợ kỹ thuật | **Cấm ở cấp chính sách dự án** (`BANNED_TAGS` + tách lớp `06b_AUDIO_DESIGN.md`) để tránh tiếng thở/giọng kịch hóa và giữ track VO sạch |
| **Request Stitching & `Stability`** | `eleven_v4` hỗ trợ `previous_text`/`next_text`/`previous_request_ids` (khác `eleven_v3`). `stability` thấp = biến hóa hơn, cao = đều hơn | Chỉ gửi `stability` + `similarity_boost`; **không** mặc định gửi `style`/`speed`/`speaker_boost` |
| **Phiên âm IPA nội tuyến & từ ngoại ngữ (`VI`)** | `eleven_v4` có cú pháp `"/IPA_transcription/"` | **Owner chốt `2026-12-22` (`lam-di`, `Trọng Nhân`, `eleven_v4` VI):** `"/pa.ʁi/"` **bị lỗi** khi nghe thật → **cấm nhúng IPA `"/.../"` trong TTS tiếng Việt**; với từ tiếng Anh, từ mượn và từ viết tắt ngoại ngữ trong TTS tiếng Việt **luôn dùng phiên âm tiếng Việt** (vd: `CV` → `xi-vi`, `Paris` → `Pa-ri`, `vest` → `vét`), ghi dạng chữ hiển thị phụ đề tại `05b §2` |

### 1.2. Chuẩn QA Giọng kể dài (ACX / Thực hành audiobook chuyên nghiệp)
*(Nguồn kiểm 2026-12-22: chuẩn sản xuất & QA audiobook ACX / Audible.)*
- **Character Bible & Nhất quán giọng:** mỗi vai giữ một hồ sơ giọng cố định (cao độ, vị trí âm, nhịp, `Voice ID`) xuyên suốt tập để tránh trượt giọng.
- **Biến thiên nhịp (`Variable Tempo`) & vi động lực (`Micro-dynamics`):** không đọc một tốc độ/âm lượng phẳng từ đầu đến cuối; phân biệt rõ lời dẫn và lời thoại.
- **Đồng nhất bản vá (`Pick-up Consistency`):** câu thu/gen lại phải khớp năng lượng và không gian âm thanh với các câu kề → mọi sửa đổi lời/tag làm mất hiệu lực `PASS` của câu đó và câu kề trong Request Stitching.
- **Giới hạn kỹ thuật:** ACX dùng `-23` đến `-18 dB RMS` / peak `-3 dB`; dự án YouTube dùng **`-14.0 LUFS` / true peak `≤ -1.0 dBTP`** (`D-185`).
- **Kiểm nghe người thật là bắt buộc:** máy chỉ kiểm cấu trúc/chỉ số; mạch diễn xuất và cảm xúc bắt buộc qua nghe `1×`.

### 1.3. Đo thực tế trên kho `05b_VOICE_PRODUCTION.md` trong repo (2026-12-22)
*(Đo tự động bằng script trên 13 tệp có câu thoại thực ở `AMN-13` và `AMN-16`.)*

| Ngách | Định dạng / Layout | Số câu (`n`) | Có gắn tag | Tỷ lệ | Ghi chú |
| :--- | :--- | :---: | :---: | :---: | :--- |
| `AMN-13` (EN doc) | Long `DUAL` (`mcnamara-electronic-fence`) | `239` | `53` | **`22.2%`** | `12` tag tiết chế (`curious`, `thoughtfully`, `conversational`...) |
| `AMN-13` (EN doc) | Long/Short `3b+4` (3 tập cũ) | `70–95` | `100%` | **`100.0%`** | Gắn nhãn sắc thái nhẹ cho từng câu (`[storytelling]`, `[measured]`...) |
| `AMN-16` (VI story) | Long `1STR` (`ali-baba`, `lam-di`) | `173–242` | `67–92` | **`38.0–38.7%`** | `12–14` tag tiếng Anh đã thử trên `eleven_v4` |
| `AMN-16` (VI story) | Short `1STR` (`aladdin`, `ali-baba`, `lam-di`) | `10–28` | `8–18` | **`63.6–80.0%`** | Câu ngắn đổi nhịp nhanh nên tỷ lệ tag tự nhiên cao hơn bản dài |

> **Kết luận hiệu chuẩn:** **Không tồn tại một ngưỡng phần trăm tag duy nhất đúng cho mọi ngách và mọi độ dài.** Điều này khớp với [`05b_VOICE_PRODUCTION.template.md`](../artifact-templates/05b_VOICE_PRODUCTION.template.md) (*"không đặt quota tag hay allowlist cứng thiếu căn cứ"*). Do đó tầng `Common` **chỉ báo cáo tỷ lệ**, không áp ngưỡng cứng; ngưỡng tham khảo (nếu có) thuộc cấp **Ngách + Định dạng**.

---

## 2. Phân tầng Kiểm định: `Common` (Dùng chung) vs. `Niche` (Riêng từng ngách)

### 2.1. Tầng `Common` (`VA-C01..VA-C06`) — Áp dụng cho MỌI ngách
Chạy bằng `python .github/scripts/check_voice_acting.py <05b> [--script <05>]` (profile mặc định: `common`). Hỗ trợ cả 3 layout: `SINGLE_STREAM` (`§4`), `DUAL` (`§4b` TSV, tự ánh xạ từng `T-ID` về beat `Bnn` từ `§3b`/`§4` để kiểm cục bộ `[NO-HUMOR ZONE]`), và `3b+4`.

| Mã | Quy tắc dùng chung | Nguồn gốc | Mức |
| :--- | :--- | :--- | :---: |
| **`VA-C01`** | **Nhất quán bảng Vai / Voice ID (`K2`):** khi `05b` có bảng `Vai`, mỗi vai thực dùng ở `§4`/`§4b` phải ánh xạ 1:1 tới 1 dòng riêng; **cấm gộp nhiều vai trong 1 dòng** (tránh khóa nhầm Voice ID) | ACX Character Bible + lỗi thật `lam-di` (`KHÁCH, NGƯỜI HẦU`) | `FAIL` |
| **`VA-C02`** | **Sạch thẻ cấm & SSML:** `0` thẻ trong `BANNED_TAGS` (`strip_voice_tags.py`), `0` `<break>` SSML, `0` `[pause]`/`[nghỉ]` nhúng trong chữ TTS | `eleven_v4` docs + `D-212` + `strip_voice_tags.py` | `FAIL` |
| **`VA-C03`** | **Tách VO khỏi SFX (`Anti-Fake-SFX`):** cấm mô tả âm môi trường/tiếng động (`rain`, `wind`, `thunder`, `door`, `explosion`, `music`, `applause`, `laugh track`, `sfx`...) trong chữ TTS | Chính sách tách `06b_AUDIO_DESIGN.md` + `elevenlabs-audio.md` | `FAIL` |
| **`VA-C04`** | **Khớp danh sách tag khai báo với thực dùng:** nếu `05b` có khai danh sách tag ở header (`Audio Tags dùng:` / `Tập Audio Tags đã duyệt`), mọi tag khai báo và thực dùng phải khớp | Lỗi thật `lam-di` (khai thừa 3 tag không dùng) | `WARN` |
| **`VA-C05`** | **Báo cáo số liệu diễn xuất (không quota cứng):** thống kê số cảnh, số câu, tỷ lệ gắn tag, số tag duy nhất, cảnh có `0` tag, và số cảnh ghi đủ 5 yếu tố diễn xuất vs. ghi chú 1 dòng | Đo thực nghiệm 13 tệp kho repo + `05b` template | `INFO` |
| **`VA-C06`** | **Bảo vệ vùng `[NO-HUMOR ZONE]` (khi có khai báo):** mọi cảnh/beat được đánh dấu `[NO-HUMOR]`/`không đùa` trong `05` hoặc `05b` phải có **`0` tag hài** | Chính sách đạo diễn (`AMN-13`, `AMN-16`) | `FAIL` |
| **`VA-C07`** | **Phủ đủ nhóm tag trong `Scratch A/B` (chống điểm mù audition):** mọi nhóm sắc thái thực dùng (`laugh/reaction`, `humor/wit`, `warm/reflective`, `somber/measured`, `curiosity/energy`), **cộng mọi tag ghép mô tả mới và câu đa tag chuyển tông giữa dòng**, phải có ít nhất `1` `T-ID` đại diện trong mẫu nghe thử; kiểm bằng `--audition-ids T01,T02,...` | Điểm mù thật `lam-di` `2026-12-22` (quên test `[chuckles]`, `[mischievously]`, `[sarcastic]`) & mở rộng đa tag/tag ghép `2026-12-27` | `INFO` / `FAIL` |

### 2.2. Tầng `Niche` — Cách từng ngách mở rộng mà không ép nhau
Mỗi ngách giữ quy tắc thẩm mỹ, từ vựng tag đã kiểm STT và dải tham khảo riêng trong `Docs/Niches/<niche>/rules/03_STYLE_GUIDE.md` (không đưa phong cách riêng lên `Common`):

- **Ví dụ `AMN-16` (`--profile amn16`):** thêm `VA-N16-01` (đối chiếu tập 15 tag đã thử STT trên `eleven_v4` VI), `VA-N16-02` (tham khảo mật độ theo **dài/ngắn** từ thực nghiệm repo: Long ~`25–50%`, Short ~`50–85%` — chỉ `WARN` tư vấn, không `FAIL`), `VA-N16-03` (cảnh báo tư vấn chuyển đột ngột tag hài → `[sad]` cách ≤ 2 câu không có đệm).
- **Các ngách khác (`AMN-8`, `AMN-13`, `AMN-14`, `AMN-15`, `AMN-17`):** dùng mặc định `--profile common`; khi ngách có dữ liệu STT/audition riêng thì khai thêm profile riêng (không dùng chung tập tag hài của `AMN-16`).

### 2.3. Chọn kênh sinh audio (`MCP` vs. `Python REST API + Request Stitching`)

Cả hai định dạng `05b` (`SINGLE_STREAM §4` lẫn `DUAL §4b TSV`) đều chạy được bằng cùng một công cụ Python dùng chung [`.github/scripts/gen_elevenlabs_tts.py`](../../../../.github/scripts/gen_elevenlabs_tts.py) (mặc định `--dry-run`, không chi tiền khi chưa truyền `--execute`):

| Tình huống | Kênh bắt buộc / khuyến nghị | Lý do kỹ thuật |
| :--- | :--- | :--- |
| **Nhánh A · Audition / `Scratch A/B` (`≤ 10` take)** | **ElevenLabs MCP `creative_generate_speech`** | Có player nghe ngay trên flow canvas, không cần API key, hưởng giảm 50% MCP discount khi còn hiệu lực. **Phủ đủ `VA-C07` + tag ghép + đa tag giữa dòng** trước khi gen batch. |
| **Nhánh A · Gen chính thức (`> 10` câu, `D-212`)** | **Python REST API (`gen_elevenlabs_tts.py`)** | Truyền **`previous_text`/`next_text` + `previous_request_ids` (Request Stitching)** giữ hơi đọc liền mạch, tải thẳng file + xuất `manifest.json` / `durations.json`. |
| **Nhánh B · `vibi.pro` (tiết kiệm VND)** | **REST `https://api.vibi.pro` hoặc MCP `https://api.vibi.pro/mcp`** | Dùng cùng `voice_id` và `xi-api-key` (`VIBI_API_KEY`); app có `Eleven v4` (Owner kiểm `2026-12-27`). **Khác biệt:** gọi async polling (`202` → `GET /v1/history/{id}`), chưa có Request Stitching trong `/llms.txt` → bắt buộc xác nhận `model_id` qua `GET /v1/models` và nghe nối 2–3 câu trong `Scratch A/B`. |

---

## 3. Ranh giới Bắt buộc & Câu hỏi Mở

- **Máy không thay thế tai người:** `check_voice_acting.py` + `check_voice_sync.py` + `Scribe STT` chỉ xác minh kỷ luật văn bản và đồng bộ; **nghe duyệt `1×` bằng tai Owner (`Voice Quality Gate`)** là cổng duy nhất kết luận được diễn xuất có tự nhiên, có duyên và đúng ý đồ hay không.
- **Kết quả thực nghiệm & quy định đã xác nhận (`2026-12-22`, Owner nghe `1×`, `Trọng Nhân`, `eleven_v4` VI, flow `Q2XVzYS5jrMydhY4NCl6`):**
  1. `"/pa.ʁi/"` (IPA nội tuyến) **bị lỗi** trên `eleven_v4` tiếng Việt → **không dùng `"/.../"`** trong payload TTS tiếng Việt.
  2. **Từ tiếng Anh / ngoại ngữ / viết tắt trong TTS tiếng Việt luôn dùng phiên âm tiếng Việt** (Owner chốt `2026-12-22`, vd: `CV` → `xi-vi`, `Paris` → `Pa-ri`, `vest` → `vét`; ghi dạng hiển thị phụ đề ở `05b §2 Từ điển phát âm`).
  3. Sáu tag `[dryly]`, `[thoughtful]`, `[warmly]`, `[chuckles]`, `[mischievously]`, `[sarcastic]` **PASS** bằng tai Owner trên `Trọng Nhân` (`eleven_v4` VI).
  4. **Đang chờ `Scratch A/B` (`2026-12-27`, `lam-di` `05b`):** Owner cho phép **đa tag chuyển tông giữa dòng** và **3 tag ghép mô tả mới** (`[calm, guarded]`, `[cold, restrained]`, `[restrained, weary]`) — chưa đánh dấu `PASS` cho tới khi nghe thật `1×`.
- **Câu hỏi mở cần đo thêm:**
  1. Cần thu thập thêm số đo mật độ tag & điểm nghe của Owner ở `AMN-14`, `AMN-15`, `AMN-17` trước khi đề xuất bất kỳ profile mở rộng nào cho các ngách đó.
