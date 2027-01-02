# 05b — Hồ sơ Sản xuất Giọng đọc · Làm Đĩ (Single-Stream · Audio Tags · Bản khóa 2026-12-27)

- **Video:** Làm Đĩ (`lam-di-vu-trong-phung`), bản dài `16:9`, tiếng Việt (`AMN-16`)
- **Ngày lập:** `2026-12-27` · **Cập nhật đồng bộ `EP01_FULL` (`SC-01 → SC-03.01`):** `2027-01-02` theo [05_SCRIPT.md](05_SCRIPT.md) (`dee4b9f7`) & [SERIES_EP01_FULL.md](SERIES_EP01_FULL.md) (`SC-04 → Epilogue` giữ nguyên)
- **Trạng thái:** 🟢 **`EP01_FULL` (`SC-01 → SC-03.01`, `135` `T` + `3` đóng gói = `138` clip) ĐÃ ĐỒNG BỘ & THU XONG (`2027-01-02`):** **`74` file mới** tại `voice/ep01-full-rework-2027-01-02/` (`71` `T` + `3` `EP01_FULL_*`/`EP02_BRIDGE`, **`477.134 s`**, **`2,995` credits delta** theo `manifest.json`, **`STT 0` lỗi thật**, `[-18.2, -17.8] LUFS`, `TP ≤ -1.7 dBTP`) + **`64` WAV tái dùng** (`4` `sc01-regen-2026-12-29/` + `3` `sc02-regen-2026-12-30/` + `57` `locked-2026-12-27/` → **bắt buộc chuẩn hóa toàn bộ `138` clip về `-18.0 LUFS` khi mix `vidkit`**). `SC-04 → Epilogue` (`665` `T` cũ) **không đụng trong lượt này** (xem `§5.0` & `§5a`).
- **Quy mô thật (đo trực tiếp từ `05_SCRIPT.md`):** **`21` tiêu đề cảnh** (`01–20` + `03.01 Nhà nứt` + `Epilogue 60,0 s` không lời) · **`785` câu `T`** (`0` block `[HÌNH/ÂM]` đưa vào TTS) · **`21,116` từ nguyên vẹn / `101,289` ký tự TTS** · **`558.65 s` nghỉ khóa** *(đếm trực tiếp từ `§4` khớp 1:1 `05_SCRIPT.md`; so với mốc `789` câu `561.85 s`, bỏ `4` câu meta cuối `SC-01` giảm `0.85×3 + 0.65 = 3.20 s`)*
- **Thời lượng thực đo (`durations.json` — mốc `790` clip cũ, tạm tính trước khi gen lại `5` câu hook `SC-01` & loại `4` WAV đã bỏ):** **`01:45:31.00` (`6,331.004 s`) VO** *(đo từ kho WAV cũ `790` clip `2026-12-27` — chưa cập nhật cho tới khi thay `5` WAV mới, loại `4` WAV cũ cuối `SC-01` (`27.473 s` bản cũ) và `1` clip cũ trước `T003`)* · cộng **`558.65 s` nghỉ khóa** + **`452.0 s` (`95` block `GIỮ HÌNH`)** + **`60.0 s` Epilogue** ≈ **`02:03:05` (`123.1` phút, tạm tính dựa trên mốc `790` clip cũ, chưa tính `22` block `[HÌNH/ÂM]` không ghi giây)**.
- **Audio Tags dùng:** `[brisk]`, `[calm, conversational]`, `[calm, weary]`, `[chuckles]`, `[clipped]`, `[confident]`, `[confused]`, `[conversational]`, `[cool, poised]`, `[curious]`, `[disbelieving]`, `[dryly]`, `[excited]`, `[flatly]`, `[flustered]`, `[gentle, close]`, `[gentle, reflective]`, `[guarded]`, `[hesitant]`, `[hollow]`, `[low tone]`, `[icy]`, `[low, steady]`, `[low, threatening]`, `[measured]`, `[mischievously]`, `[quietly]`, `[quietly, bitter]`, `[quietly, firmly]`, `[quietly, trembling]`, `[quietly, weary]`, `[sarcastic]`, `[slightly hushed]`, `[smooth]`, `[smug]`, `[sober]`, `[softly]`, `[steady]`, `[stern]`, `[surprised]`, `[tender]`, `[thoughtful]`, `[tired, flat]`, `[urgent]`, `[warmly]`, `[wryly]`, `[conversational, steady]`, `[dryly, steady]`, `[mischievously, steady]`, `[sarcastic, steady]`, `[wryly, steady]`, `[dryly, steady, reciting poetry]`, `[mischievously, steady, reciting poetry]`, `[sarcastic, steady, reciting poetry]`, `[steady, reciting poetry]`, `[wryly, steady, reciting poetry]`
- **Phân loại tag (`BANNED_TAGS` documentary cũ đã bỏ `2026-12-29`):** **`14`** tag đơn `AMN-16` đã test STT (`chuckles, confident, confused, conversational, curious, dryly, excited, measured, mischievously, sarcastic, sober, surprised, thoughtful, warmly`; chủ ý bỏ `[sad]` = `0` lượt) · **`28`** tag diễn xuất & cận mic mới (`brisk, calm, weary, clipped, cool, poised, disbelieving, flatly, flustered, gentle, close, guarded, hesitant, hollow, hushed, icy, low, steady, low, threatening, quietly, quietly, bitter, quietly, trembling, quietly, weary, smooth, smug, softly, steady, stern, tender, tired, flat, urgent, wryly` — chủ ý bỏ `[sighs]` = `0` lượt, bỏ `[whisper]` = `0` lượt theo tai owner `2026-12-29` *mất tự nhiên tiếng Việt, thay bằng `[low tone]`*; **tất cả `42/42` khai đủ header & phủ `100%` tại `§5b` `Scratch A/B`**). *(Lưu ý công cụ: `check_voice_acting.py` tách dấu phẩy trong thẻ ghép khi đọc `VA-C04` — kiểm độc lập xác nhận `0` thẻ thiếu/dư.)*
- **Thống kê tag:** **`608/785` câu = `77.5%`** *(bù thiếu Request Stitching trên `vibi.pro`, dưới trần `85%`)* · **`126` câu đa tag (`0` chuyển tag gắt `< 12` từ)** · **`748` lượt tag** · **`43` tag duy nhất** · **`0` tag cấm engine (`<break>`/`[pause]`/`[nghỉ]`/SFX)** · **`0` vi phạm `[NO-HUMOR ZONE]`** · **`[sad]` = `0`** · **`[sighs]` = `0`**
- **So với kho `348` WAV cũ (`locked-2026-12-24`):** vì đổi `HUYỀN` → `Linh` và `CHA HUYỀN` → `Dzung's Voice` cộng nâng cấp tag, bản `locked-2026-12-27` đã gen mới toàn bộ trên `vibi.pro` `eleven_v4`; đợt sửa hook `SC-01` `2026-12-28` chỉ cần gen lại **`5` câu (`390` ký tự)**, giữ nguyên `T001`, `T001.01`, `T003` (`nghỉ 0,45 → 0,60 s`), `T004`.

---

## 1. Cấu hình giọng (`K2` · 13 vai thực dùng)

- **Kiểu kể:** `K2` nhiều giọng theo đúng `13` vai trong bản khóa `05_SCRIPT.md` (`NGƯỜI DẪN` chiếm **`80.1%`** số câu theo hướng *narrator-led* `CH-9`). Không gộp vai khác nhau vào chung một dòng (`VA-C01`).
- **Model:** `eleven_v4`, `language_code="vi"`, mỗi câu một file `.wav` `44.1 kHz` mono PCM16 (`D-212`). Khoảng nghỉ nằm ở `timeline.json`, **tuyệt đối không** nhúng `<break>` hoặc `[pause]`/`[nghỉ]`.
- **Thông số khóa & đề xuất nâng cấp (`2026-12-29`):** `similarity_boost=0.78`, `language_code="vi"`, không gửi `style`, `speed`, `speaker_boost`, SSML. **Thay `stability=0.50` phẳng bằng `--stability-map stability-map.json`** (`21` mức cảnh `0.40–0.60` + đỉnh cảm xúc `0.36–0.68`, xem `§1c`). **⚠️ Cảnh báo `atempo=0.90` (`NGƯỜI DẪN`):** kéo chậm toàn tập xuống `90%` có nguy cơ làm bẹt nhịp hài (`SC-01`, `SC-02`, `SC-03`, `SC-10`), mờ phụ âm xuýt và giảm độ căng ở câu ngắn; **khuyến nghị chạy `Scratch A/B` `atempo=0.90` vs `0.95` vs `1.00`** trên thoại hài `SC-01` (`T005.03`, `T007`) và cảnh thân mật `SC-07` (`T128`, `T129`) trước khi chốt hậu kỳ *(0 credit, chỉ test FFmpeg trên audio sẵn)*.
- **Kênh sinh audio:**
  - `Scratch A/B` (`≤ 10` take): ElevenLabs MCP `creative_generate_speech` (chọn lọc đại diện mọi nhóm tag + vai mới + từ ngoại ngữ).
  - Full batch (`> 10` câu): Python REST API + Request Stitching (`previous_text`/`next_text` cùng cảnh), chạy `--dry-run` báo chi phí trước khi xin duyệt `--execute`.
- **Voice ID:** kế thừa `10` vai từ [voices.json](voices.json) (`locked-2026-12-24`), bổ sung **`3` vai đề xuất mới** (`CHỦ KÊNH`, `NGÂN`, `GIÁO SƯ KHIÊU VŨ`) — chờ Owner chốt trước khi gen.

| Vai | Số câu | Từ | Ký tự TTS | Chất giọng & Định vị | Voice ID | Trạng thái |
| :--- | ---: | ---: | ---: | :--- | :--- | :--- |
| NGƯỜI DẪN | 629 | 17,414 | 82,908 | Ngoc Ngan - Vietnamese Storyteller (chuẩn, lớn tuổi, trầm) — nam lớn tuổi/trầm kể chuyện cổ điển, tỉnh bơ hóm khô đúng chỗ, nghiêm tĩnh ở vùng không đùa | `qLk6yIwQI3GT5JfYLzBU` | Kế thừa `voices.json` |
| HUYỀN | 59 | 1,060 | 5,453 | Linh - A clear, bright, and warm Northern (Bắc, trong trẻo, sáng ấm — owner chốt 2026-12-27 thay `Momo`) — đầu trong trẻo, giữa sắc lạnh, cuối điềm tĩnh giữ phẩm giá | `4jsOeH77EQG67sG0KIPH` | Owner khóa `2026-12-27` |
| KIM | 22 | 819 | 3,890 | Huy Bùi - Firm, Calm and Professional (Bắc, trung niên) — nam trung niên, tự mãn khoe vợ rồi lạnh gắt khi đối chất | `VkftF4RyfVI5yIYa6wFa` | Kế thừa `voices.json` |
| TÂN | 21 | 700 | 3,390 | Tony Hoang (Bắc, trẻ, tự tin) — nam trẻ, ngọt trơn tru, lịch thiệp nhưng thoái thác khéo | `K7ewtjKRNtwwt3lKQ6M0` | Kế thừa `voices.json` |
| LƯU | 20 | 400 | 2,004 | Anh Dung - Relaxed (Bắc, trẻ) — nam trẻ, hiền, nghèo tự trọng, khóc thật ở `SC-05` | `Lsc171NcFs5XTSQSs65p` | Kế thừa `voices.json` |
| QUÝ | 9 | 127 | 664 | Hoang Son - Warm & Soft (Bắc, trẻ) — nam trẻ, ngập ngừng, si tình hình bóng rồi buông mũ cuối phim | `iR5k1BKfxyFKNJ628A79` | Kế thừa `voices.json` |
| CHA HUYỀN | 9 | 168 | 792 | Dzung's Voice (lớn tuổi `old`, nam — owner chốt 2026-12-27 thay `Trong Nguyen`) — gia trưởng, gằn giọng phán quyết | `6CUMYTmKhmikEDVFh7wp` | Owner khóa `2026-12-27` |
| CHỦ KÊNH | 6 | 195 | 1,004 | Hoàng Anh 3 — giọng thật của Owner (`QBan3PftbJbxr3R3nEOR`, `cloned` trên ElevenLabs — owner khóa `2026-12-29` thay `suTVCcP9E3x5q1uX2iMu`) — tâm sự thật lòng (`T343.10–T343.15`), tách hẳn giọng 1930 | `QBan3PftbJbxr3R3nEOR` | Owner khóa `2026-12-29` |
| MẸ HUYỀN | 4 | 42 | 238 | Ms Quin - Soft, Clear (Bắc, trung niên) — nữ trung niên, lễ giáo cam chịu, gắt vì sợ | `W1EobEchs73BviCXuqmA` | Kế thừa `voices.json` |
| NGÂN | 2 | 44 | 223 | Lan Anh - Northern Vietnamese Female (Bắc, trẻ — dùng chung BẠN GÁI, đề xuất) — nữ trẻ Bắc, lanh, vô tư | `pz0gj8dO9QMrQeD0KDR2` | Đề xuất mới |
| GIÁO SƯ KHIÊU VŨ | 2 | 82 | 417 | Xuan Hi - Emotional, Warm & Gentle (chuẩn, trung niên — đề xuất mới) — nam trung niên, bóng bẩy trơn tru kiểu thầy dạy nhảy 1930 | `TSQmL8GUTyX83rgaewuP` | Đề xuất mới |
| BÀ HAI | 1 | 35 | 175 | Ngọc Huyền - Warm & Expressive (Bắc, trẻ) — nữ trẻ Bắc, khéo léo nói đỡ nhà chồng | `SlIbvAdjmZF2ISXRI3SJ` | Kế thừa `voices.json` |
| KHÁCH | 1 | 30 | 131 | Tung Anh - Narration & Entertainment (chuẩn, trung niên) — nam trung niên, rộn ràng khen sáo rỗng | `cKxI7IOUsPeiDfNgV1cE` | Kế thừa `voices.json` |

### 1c. Vai phụ mới phát sinh cho `EP01_FULL` (`SC-02` · `2027-01-02`, đã thu `ep01-full-rework-2027-01-02/`)

| Vai | Số câu | `T-ID` | Voice ID & Xử lý hậu kỳ | Ghi chú casting |
| :--- | ---: | :--- | :--- | :--- |
| `CÔ EM` *(em gái cha)* | 2 | `T021.08.2`, `T021.08.7` | `SlIbvAdjmZF2ISXRI3SJ` (`Ngọc Huyền - Warm & Expressive`, dùng chung `BÀ HAI`) | Lém lỉnh, buột miệng *"Đẻ ra đằng nách"* |
| `VÚ GIÀ` | 4 | `T021.08.12`, `T021.08.14`, `T021.08.16`, `T021.08.18` | `W1EobEchs73BviCXuqmA` (`Ms Quin - Soft, Clear`, dùng chung `MẸ HUYỀN`) + **`PA-A` FFmpeg `post_fx`** | `asetrate=44100*0.9170040432,aresample=44100,atempo=1.0468874,equalizer=f=300:t=q:w=1.0:g=1.5` (hạ trầm ~1,5 cung, ấm `+1.5 dB @300 Hz`, già dặn làu nhàu) |
| `CÔ GIÁO` | 1 | `T021.08.21` | `pz0gj8dO9QMrQeD0KDR2` (`Lan Anh - Northern Vietnamese Female`, dùng chung `BẠN GÁI`/`NGÂN`) | Trẻ đẹp, tự nhiên, lịch thiệp |
| `CẢ NHÀ` *(đồng thanh)* | 1 | `T021.08.25` | **`ENSEMBLE` ghép `3` lớp:** `CHA HUYỀN` (`6CUMYTmKhmikEDVFh7wp`) + `MẸ HUYỀN` (`W1EobEchs73BviCXuqmA`) + `CÔ EM` (`SlIbvAdjmZF2ISXRI3SJ`) | Đồng thanh *"Câm ngay! Rõ con nhà vô phúc!"* |

### 1b. Chỉ đạo tổng thể — Đạo diễn ngược (`Restraint-First`)
Không minh họa nhãn cảm xúc. Giọng chọn **supplement** (bổ sung tầng mỉa/bối cảnh lời thoại chưa nói), **counterpoint** (đọc phẳng trước biến cố đau để khán giả tự thắt lòng), hoặc **withhold** (để khoảng nghỉ và tiếng nền làm việc). Hài tỉnh bơ chỉ nằm ở `NGƯỜI DẪN` nhắm vào đạo đức giả, thói phô trương, *Âu hóa nửa mùa* — **không bao giờ cười trên Huyền, học trò, hay nạn nhân**. Vùng không đùa **`[NO-HUMOR ZONE]`**: `SC-08` (từ `T144` tới hết cảnh), `SC-12`, `SC-14`, `SC-16`, `SC-18`, `SC-19`; riêng `SC-06` (`T105.*`) và `SC-11` (`T216.*`) giữ tuyệt đối kín đáo, không rên thở gợi dục.

---

## 2. Từ điển phát âm & Phiên âm ngoại ngữ (`VI`, không dùng inline IPA)

Theo quy định `elevenlabs-audio.md` (`eleven_v4` tiếng Việt): **cấm nhúng IPA `"/.../"`**. Mọi từ tiếng Anh, tiếng Pháp, từ mượn và địa danh nước ngoài trong `§4` đã chuyển sang phiên âm tiếng Việt; phụ đề `.srt` giữ nguyên dạng hiển thị gốc dưới đây.

| Dạng gốc / Phụ đề `.srt` | Payload TTS (`§4`) | Ghi chú kiểm nghe |
| :--- | :--- | :--- |
| `entrainer` | `ăng-tre-nê` | Nghe kiểm tự nhiên tiếng Việt, không đọc đánh vần Anh/Pháp |
| `Paul Bert` | `Pôn Be` | Nghe kiểm tự nhiên tiếng Việt, không đọc đánh vần Anh/Pháp |
| `Maurice Long` | `Mô-rít Lông` | Nghe kiểm tự nhiên tiếng Việt, không đọc đánh vần Anh/Pháp |
| `Angkor` | `Ăng-co` | Nghe kiểm tự nhiên tiếng Việt, không đọc đánh vần Anh/Pháp |
| `Paris` | `Pa-ri` | Nghe kiểm tự nhiên tiếng Việt, không đọc đánh vần Anh/Pháp |
| `CV` | `xi-vi` | Nghe kiểm tự nhiên tiếng Việt, không đọc đánh vần Anh/Pháp |
| `vest` | `vét` | Nghe kiểm tự nhiên tiếng Việt, không đọc đánh vần Anh/Pháp |
| `Plot twist` | `Plót tuýt` | Nghe kiểm tự nhiên tiếng Việt, không đọc đánh vần Anh/Pháp |
| `red flag` | `rét flác` | Nghe kiểm tự nhiên tiếng Việt, không đọc đánh vần Anh/Pháp |
| `showroom` | `sô-rum` | Nghe kiểm tự nhiên tiếng Việt, không đọc đánh vần Anh/Pháp |
| `brochure` | `brô-sua` | Nghe kiểm tự nhiên tiếng Việt, không đọc đánh vần Anh/Pháp |
| `profile` | `prô-fai` | Nghe kiểm tự nhiên tiếng Việt, không đọc đánh vần Anh/Pháp |
| `manifest` | `ma-ni-phét` | Nghe kiểm tự nhiên tiếng Việt, không đọc đánh vần Anh/Pháp |
| `Tinder` | `Tin-đơ` | Nghe kiểm tự nhiên tiếng Việt, không đọc đánh vần Anh/Pháp |
| `Gen Z` | `Gen Dét` | Nghe kiểm tự nhiên tiếng Việt, không đọc đánh vần Anh/Pháp |
| `combo` | `com-bô` | Nghe kiểm tự nhiên tiếng Việt, không đọc đánh vần Anh/Pháp |
| `VIP` | `víp` | Nghe kiểm tự nhiên tiếng Việt, không đọc đánh vần Anh/Pháp |
| `simp` | `xim` | Nghe kiểm tự nhiên tiếng Việt, không đọc đánh vần Anh/Pháp |

- **Tên riêng & từ dễ nhầm:** `Huyền`, `Quý`, `Lưu`, `Kim`, `Tân`, `Ngân`, `Vũ Trọng Phụng` (`T012`, `T348.01`), `Sông Hương`, `Mai Lĩnh`, `Tam Thanh`, `Vọng Các`, `Nam Vang`, `Ai` (đại từ, không đọc *A-I*). Đã bỏ dấu sao markdown `*Làm đĩ*` trong payload TTS tại `T012`, `T348.01`.

---

## 3. Ngắt nghỉ & Phân tích cảnh dùng chung (`21` cảnh)

Toàn bộ khoảng nghỉ (`0,35–0,45 s` đối đáp nhanh; `0,60–0,85 s` chuyển ý/đau; `1,00–1,60 s` hook/lắng) nằm ngoài TTS ở `timeline.json` (`D-212`). Các block `[HÌNH/ÂM — KHÔNG ĐỌC · GIỮ HÌNH <số> s]` của `05_SCRIPT.md` được chuyển giao nguyên vẹn sang Tầng 6 (`06`/`06b`), **tuyệt đối không đọc thành tiếng**.

### 3a. Bảng phân tích kịch tính 5 yếu tố (`direct-voice-acting` · dùng chung với Hình & Âm)

| Cảnh | Câu hỏi kịch tính | Muốn / Giấu | Dịch chuyển nhận thức | Điểm chuyển cảm xúc | Cấm lặp & Lựa chọn giọng |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `SC-01` — Mở khung — gặp lại | Hai người đàn ông từng biết Huyền thuở đi học có dám nghe hết câu chuyện không? | Huyền bỡ ngỡ rồi nghẹn tự thương thân; Quý giữ mác mô phạm rồi thất thanh; Người kể rủ đi chơi *tửu, sắc, yên, đổ*. | Gặp lại đèn đỏ → `1` giờ trước (`T005.03–07`) → nhận ra Huyền → khóc cảm ơn (`T011.01`) → đặt vở (`T011.901`) → *"vì sao nó hư?"* (`T012`). | `T001` phẳng; `T005.03–07` hài khô; `T009.03–T011.01` nghẹn dần; `T012` trầm mở vở. | Đồng bộ `2027-01-02` (`41` `T`, `T011.01 → T011.901`). |
| `SC-02` — Câu hỏi không ai trả lời | Vì sao câu hỏi đầu đời của Huyền bị cả nhà gạt đi và trừng phạt? | Huyền hỏi thật từ bé tới lớn; người lớn nói dối/gạt vì sợ; cha dùng đòn xe điếu khóa im lặng. | Sân trường → chuyện bé hỏi bụng mẹ (`CÔ EM`), vườn gà (`VÚ GIÀ`), cỗ giỗ (`CÔ GIÁO`/`CẢ NHÀ`) → **đòn xe điếu `[KHÔNG HÀI]` (`T021.08.26–28`)** → chiều khâu áo lớn hơn (`T021.09–T024`). | `T017–T019` hóm nhẹ; `T021–T021.08.25` ngây thơ rồi sững; **`T021.08.26–28` `[KHÔNG HÀI]`**; `T024.02–T025.02` sắc gọn. | Bỏ `6` câu bình hiện đại cũ; thêm `4` vai phụ mới (`59` `T`, `2027-01-02`). |
| `SC-03` — Cái quần trắng | Tại sao một chiếc quần trắng đủ để người cha gọi con gái mình là *đồ đĩ*? | Cha giữ thể diện; mẹ sợ miệng đời; Huyền lễ phép (`T031.01`) rồi im lặng giữ quần trắng. | Buổi chiều yên → cha quát → mỉa gọn màu quần (`T034.05–08`) → **trích nhật ký `T035.02.1`** → áo trắng giày đầu (`T035.03`). | `T030` êm đứt ngang `T031`; `T034.05–08` mỉa gọn; `T035.02.1` trang trọng lắng. | Bỏ `7` câu bình hiện đại & `BGM-57` khỏi Tập 1 đầy đủ (`20` `T`, `2027-01-02`). |
| `SC-03.01` — Nhà nứt | Khi chính người cha đạo đức nhất nhà phá vỡ giới hạn, Huyền còn tin ai? | Cha giữ hai bộ luật; mẹ về quê; Huyền mất lòng tôn kính cha. | Montage → cha chơi bời đêm khuya, rước vợ bé (`T039` mới) → dứt đùa `T041` → cliffhanger lá thư `T042`. | `T036–T040` mỉa khô; `T041` dứt đùa; `T042` hạ thấp mở Tập 2 (`SCR-04`). | Tuyệt đối không đùa từ `T041` (`15` `T`, `2027-01-02`). |
| `SC-04` — Người anh họ | Người anh họ nghèo hiền lành Lưu thực sự bước vào đời Huyền như thế nào? | Lưu muốn giữ hình ảnh đứng đắn nhưng che giấu sự ghen tuông dưới danh nghĩa họ mạc; Huyền từ dửng dưng chuyển sang chú ý. | Hook lá thư → quay về ngày Lưu ôm sách đến trọ → thiện cảm dần → Lưu sa sầm lạm quyền họ mạc → Huyền nghi đúng thủ phạm. | `T043` gợi mở; `T046.01` lắng; `T050–T050.01` mỉa nhẹ chuyện lạm quyền; `T053–T054` trêu nhẹ kiểu hồ sơ thủ phạm. | Không biến Lưu thành nhân vật phản diện lộ liễu; giữ sự nghèo và vụng về thật. *(Supplement hài khô cho thói mượn danh họ mạc; Withhold sự thật lá thư đến cảnh 05.)* |
| `SC-05` — Lá thư trong hộp lược | Người đi tra khảo lá thư có giữ được khoảng cách khi đối diện lời tỏ tình thật? | Huyền muốn bóc mẽ Lưu nhưng lộ sự run rẩy; Lưu giấu không nổi nữa, vừa khóc vừa xin giữ kín lòng mình. | Tra khảo gay gắt → nghẹn trước sự thú nhận → Lưu khóc chân thành → cao trào cảm xúc → đoạn bình hài Bách khoa → tránh mặt. | `T075–T083` giữ nghiêm/thẳng hoàn toàn; `T083.01–T083.13` phá tường hài tỉnh bơ (phân tích tâm lý); `T084` chốt hook nạn nhân tình ái. | Không chen hài hay `[dryly]` vào `T075–T083` lúc Lưu thú nhận. *(Withhold trong đối chất (`T077.01`); Counterpoint bằng đoạn bình hài khô sau cao trào.)* |
| `SC-06` — Càng tránh càng đuổi | Càng cố tránh nhau, điều gì kéo Huyền trượt nhanh hơn về phía bản năng và Lưu? | Huyền cố giữ vẻ ngoan nhưng tò mò thắng dần; Ngân vô tư kéo bạn vào cuộc vui; giáo sư khiêu vũ ve vãn sành sỏi. | Tránh mặt chung nhà → bị kéo tới tiệc khiêu vũ → đoạn bình nhảy đầm / me Tây → tập ảnh giấu kín → đêm trăng gặp Lưu. | `T096.01–T096.04` trào phúng đời; `T099/T102` giáo sư trơn tru; `T105.01–T105.10` chậm, bảo vệ (cấm gợi dục!); `T112–T112.01` lắng lạnh. | Tuyệt đối không rên thở, không gợi dục trực diện ở `T101.01`, `T105.07–T105.10`. *(Supplement văn hóa thời 1930 ở `T096.01–T096.04`; Withhold/kiềm chế ở cảnh ảnh và bước chân đêm.)* |
| `SC-07` — Đêm trăng, những câu hỏi | Trong đêm trăng, Huyền và Lưu có đủ thành thật để chọn nhau dù biết cái giá phải trả? | Huyền thách thức để thử lòng chứ không muốn nghe lời sách vở; Lưu thú nhận sự ích kỷ rồi chọn đứng cạnh em. | Đối đáp sắc lạnh → dần mở lòng → bước qua ranh giới dưới ánh trăng (ẩn dụ nửa trang trắng) → sáng ra sợ hãi → tin Kim hỏi cưới. | `T113–T124.03` đối đáp thẳng, chậm; `T128–T129` giữ trang trọng, phẳng kín; `T132.01–T132.02` kéo nhịp gấp báo tin cưới. | Không gợi dục, không lãng mạn hóa sến súa, không tag cười trong toàn cảnh. *(Withhold mạnh ở `T128–T129` (nửa trang trắng làm chứng); Counterpoint thẳng ở `T130–T132`.)* |
| `SC-08` — Ba hôm trước ngày cưới | [NO-HUMOR ZONE] Điều gì xảy ra khi cô gái trẻ vừa mất người thương vừa phải ngồi đo áo cưới? | Cha mẹ muốn giữ thể diện nhà ông phán; Lưu tuyệt vọng bất lực; Huyền muốn gào hỏi nhưng bịt miệng sau cánh cửa cài then. | Tính đường sống → tin cưới + đoạn bình xi-vi/Tinder (mỉa riêng ông phán, TRƯỚC đoạn Lưu mất!) → Lưu mất tích → tin dữ → nén khóc giữ lễ. | `T137.01–T137.04` mỉa khô riêng thói chọn rể (trước bi kịch); **từ `T144` tới hết cảnh: thẳng, phẳng, không đùa một chữ** (`T149–T153.03`). | CẤM tag cười/mỉa/hài từ `T144` đến hết cảnh; không khóc rung/kịch hóa ở `T150` — đọc phẳng đau hơn. *(Counterpoint phẳng lạnh ở tin dữ và câu hỏi không được hỏi (`T150.01`); Withhold qua khoảng nghỉ dài.)* |
| `SC-09` — Cô dâu để tang | Đám cưới nhà giàu thực chất là một lễ trao đổi hay một tang lễ giấu dưới màu gấm? | Kim muốn khoe vợ như món đồ đắt tiền; cha muốn nở mặt; Huyền chỉ còn nỗi trống rỗng và câu hỏi về sức khỏe chồng. | Pháo nổ xe hoa → Kim khoe vợ kiểu showroom / dự án ma → đêm tân hôn plot twist sức khỏe → xuất hiện Tân vét trắng. | `T158.01–T161` mỉa khô dự án ma; `T177–T177.01` deadpan lạnh; `T181.04–T181.05` chuyển sắc sang bóng dáng Tân. | Không cười vào Huyền cô dâu; hài chỉ chĩa vào lễ cưới phô trương và thói duyệt *profile* của ông phán. *(Supplement hài đen (showroom, brochure, plot twist); Counterpoint trống rỗng cho Huyền.)* |
| `SC-10` — Tiếp đãi mặn mà hơn nữa | Kim tự tay đẩy vợ vào tay Tân hay Tân đã giăng sẵn bẫy bằng sự nhẫn nại? | Kim cần mối làm ăn nên bảo vợ tiếp mặn mà; Tân muốn chinh phục bằng vẻ lịch lãm; Huyền dao động giữa tỉnh táo và khát khao được nghe. | Trường đua gặp Tân → Tân đến nhà trả sách không mở trang → những lời bóng gió → Kim giục vợ → red flag trước sáng mai đi Tam Thanh. | `T182.01` mỉa con nhà tổng đốc; `T191.01–T191.03` chậm căng; `T201.18` sắc; `T205.01` deadpan red flag; `T211.02` kéo hook đi Tam Thanh. | Không diễn Tân như phản diện hoạt hình; sự nguy hiểm nằm ở giọng ngọt bình tĩnh. *(Supplement cảnh báo khô (`red flag`); Withhold căng thẳng ở cánh cửa rèm và lời hứa.)* |
| `SC-11` — Picnic đồi cỏ và chiếc xe bên cánh đồng | Ranh giới nào thực sự bị bước qua giữa đồi cỏ Tam Thanh và chiếc xe bên cánh đồng? | Tân muốn đạt mục đích mà vẫn giữ vẻ phong lưu; Huyền vừa chạy theo cảm giác mới vừa mơ hồ về hậu quả. | Đường Lạng Sơn picnic đồi cỏ → không khí buông lơi → chiếc xe bên cánh đồng (giữ kín, tinh tế) → trở về khi trời sáng dần. | `T211.902` mở sáng; `T215.01.01` khựng căng; `T216.002–T216.003.02` rất chậm, kiềm chế tuyệt đối; `T220.03.901` trầm xuống hửng sáng. | Tuyệt đối không rên thở, không đọc gợi dục lộ liễu, không cười cợt. *(Withhold tinh tế qua chi tiết ve áo/vệt son/gió ngoài đồng; Counterpoint bình thản lúc về.)* |
| `SC-12` — Người chồng đã biết | [NO-HUMOR ZONE] Khi sự thật lộ sáng, Kim đòi lại thể diện bằng cách nào và Huyền mất gì? | Kim muốn bẻ gãy Huyền bằng bằng chứng; Huyền giữ sự cứng cỏi cuối cùng dù biết đã mất hết đường lùi. | Kim khoanh tay đối chất → liệt kê từng địa điểm (vườn hoa Pôn Be, Đấu Xảo Mô-rít Lông) → sụp đổ hôn nhân → viễn cảnh khổ nhục phía trước. | `T222.01.901` lặng đặc; `T230.005–T231` Kim lạnh và gắt dần; đoạn cuối trầm nặng chuyển vào Nam. | CẤM tag cười/mỉa; không la hét quá mức mất kiểm soát ở Kim — lạnh sắc đau hơn. *(Counterpoint giữa lời buộc tội chi tiết và sự im lặng của Huyền; Withhold cảm xúc bi lụy.)* |
| `SC-13` — Người tình không muốn cưới | Giữa lời hứa mơ hồ của người tình và thực tế dưới xó bếp, Huyền còn đặt cược được gì? | Huyền muốn tin Tân sẽ cưới mình; Tân muốn giữ an toàn, né trách nhiệm; thực tế dần đẩy cô ra khỏi cả hai ngôi nhà. | Ba bốn tháng dưới xó bếp → đối thoại với Tân (trốn tránh khéo) → quyết định gom tiền rời Hà Nội → bước lên chuyến tàu vào Nam. | `T242` phẳng lạnh; đoạn Tân thoái thác giữ lịch sự trơn tru; `T247.05.03` trầm lắng mở nghi ngờ. | Không đẩy giọng Huyền thành bi kịch gào khóc; mệt và cứng cỏi. *(Counterpoint giữa sự lạnh nhạt của Tân và câu nói bình thản; Withhold ở quyết định mua vé.)* |
| `SC-14` — Đáy bể mò kim | [NO-HUMOR ZONE] Ở xứ người không ai biết tên, hy vọng nhỏ dần đến đâu thì hóa thành tuyệt vọng? | Huyền muốn tìm lại Tân (qua Sài Gòn, Ăng-co, Vọng Các) nhưng chỉ gặp phòng trống và lời hẹn hụt. | Tìm địa chỉ hụt → đi Ăng-co/Vọng Các/Nam Vang → cạn dần hy vọng qua từng ngày đợi → câu hỏi lạnh nếu ngày mai gặp lại. | `T248` phẳng; `T248.01a–e` và `T248.02a–f` giữ nhịp đều như nhật ký đếm ngày; `T250–T252.09` trầm dần rồi hẫng. | CẤM tag cười/mỉa; không biến chuyến đi thành du lịch hào hứng. *(Supplement không gian xa lạ qua nhịp đọc mệt đều; Withhold giận dữ.)* |
| `SC-15` — Về Bắc | Khi biết chắc Tân đã xuống tàu sang Pháp, Huyền còn nơi nào để quay về? | Huyền cố chấp bước qua từng cánh cửa (nhà chồng, nhà cha mẹ, rồi căn phòng cũ ở phố đèn đỏ) để đo lòng người. | Tin Tân đi Pháp → chuyến tàu về Bắc → ba cánh cửa lần lượt khép → đứng lại trước căn phòng nhỏ → hook quyển vở. | `T260` phẳng; `T260.12–T260.20` chùng nặng; `T260.25–T260.34` điềm tĩnh, chốt sắc lạnh không công kích. | Không sến, không kết tội ồn ào; giữ nhịp đều đau rát. *(Counterpoint giữa ba cánh cửa đời người và lời kể bình thản.)* |
| `SC-16` — Quyển vở | [NO-HUMOR ZONE] Đêm khuya trở lại khung mở, ai đang giữ quyền kể và ai phải lắng nghe? | Huyền muốn đặt lại toàn bộ sự thật vào tay người đọc; Quý không còn lời thơ; người kể chỉ muốn giữ trọn lời hứa. | Trở lại căn phòng đèn đỏ khuya → quyển vở bên gối → va ly nhỏ và sự im lặng → trao quyền kể. | `T300.901` trầm đặc; `T303–T306.05` chậm, rõ chữ, không đẩy cảm xúc dư. | CẤM tag cười/mỉa; không diễn Huyền suy sụp hay van xin. *(Withhold mạnh — để quyển vở và khoảng lặng nói thay.)* |
| `SC-17` — Công bố | Khi Huyền giao hẳn thiên ký ức để công bố, Quý có còn nhìn cô như Nàng Thơ cũ? | Huyền muốn câu chuyện không bị chôn vùi; Quý đối diện sự thật làm vỡ hình tượng anh tự dựng. | Huyền dứt khoát trao vở → người kể nhận lấy → gương mặt Quý biến đổi trong im lặng. | `T320` dứt khoát phẳng; `T324–T324.10` chậm, lắng; `T327.01` dừng lại ở sự im lặng của Quý. | Không lên giọng hùng hồn kiểu tuyên ngôn. *(Counterpoint dứt khoát ở Huyền; Withhold ở sự im lặng của Quý.)* |
| `SC-18` — Quý bạc | [NO-HUMOR ZONE] Khi Huyền vừa bước xuống nhà, Quý thực sự giữ lại điều gì? | Quý muốn nhặt lại chiếc mũ và giữ bài thơ tám khổ như một thứ tình cảm đã chết; người kể lặng lẽ chứng kiến. | Chỉ còn Quý và người kể → Quý nhận ra đã hết yêu hình bóng cũ → nhặt mũ phủi bụi đội lên. | `T332.901` trầm; `T333–T335.02` chậm, phẳng, buông tay. | CẤM tag cười/mỉa Quý ở đây — bookend chiếc mũ cần sự nghiêm tĩnh cay đắng. *(Withhold qua hành động nhặt mũ phủi bụi.)* |
| `SC-19` — Nguyên văn | [NO-HUMOR ZONE] Liệu có nên công bố nguyên văn câu chuyện ấy — và người kể thật nhìn Huyền bằng mắt nào? | Quý lo ngại dị nghị; `CHỦ KÊNH` bước ra chia sẻ trải nghiệm riêng thật lòng để từ chối phán xét một chiều. | Quý hỏi có công bố nguyên văn → chuyển sang giọng riêng `CHỦ KÊNH` (`T343.10–T343.15`) → trở lại căn phòng nhỏ Hà Nội. | `T340` lo ngại; `T343.10–T343.15` **đổi hẳn sang giọng ấm, gần, chân thành của `CHỦ KÊNH`** (ngừng mỉa); `T343.15.901` trả về hiện tại. | CẤM tag cười, cấm giọng quảng cáo/giảng đạo ở `CHỦ KÊNH`. *(Supplement góc nhìn cá nhân thật; Counterpoint với sự xét nét của người ngoài.)* |
| `SC-20` — Bình minh | Khi thành phố tỉnh giấc sạch sẽ, câu hỏi nào ở lại với người xem? | Người kể trao câu hỏi mở cho khán giả tự chọn, không giảng đạo, rồi ghi nguồn tác phẩm rõ ràng. | Bình minh Hà Nội xe kéo/hàng phở → câu hỏi cuối không ép đáp án → ghi nguồn Vũ Trọng Phụng / báo Sông Hương / Mai Lĩnh 1939. | `T346–T346.02` sáng chua nhẹ; `T347–T347.04` chậm, mở; `T348–T348.01` trung tính ấm, rõ tên tác giả. | Không năn nỉ bình luận, không khép bi phẫn. *(Counterpoint giữa bình minh vô can và dư âm đêm qua.)* |

---

## 4. Kịch bản giọng theo cảnh (Single-Source · Audio Tags)

*Mỗi dòng `T` có đúng một khối ```` ```text ```` chứa lời đọc thật gửi `eleven_v4`. Bản tái đạo diễn **`2026-12-29`** áp dụng đủ **Cổng ngữ cảnh 5 lớp** ngay dưới mỗi tiêu đề cảnh, **`--stability-map stability-map.json`**, **cận mic tiết chế (`softly`, `quietly`, `hushed`, `whisper`, `sighs`)**, dấu câu diễn xuất (`…`, `—`), và neo liên tục cho kênh không có Request Stitching (`vibi.pro`). Đã loại bỏ hoàn toàn `[sad]` bề mặt và 3 tag lặp rập khuôn (`[restrained, weary]` 49×, `[cold, restrained]` 39×, `[calm, guarded]` 21×). Nguồn chuẩn duy nhất của tag là khối ```` ```text ```` dưới mỗi `T-ID`; giữ nguyên `100%` từ vựng và con trỏ file `voice/locked-2026-12-27/`.*

### `SC-01` — Mở khung — gặp lại · `T001–T012` (`41` câu · đồng bộ `2027-01-02`)
**Cổng ngữ cảnh 5 lớp (`voice-director`):**
- *1. Không gian & mic:* Phòng đèn đỏ khép kín ban đêm (cận mic, giữ hơi thấp ở `T001–T004`, `T009–T011.901`) ↔ nhà người kể 1 giờ trước (`T005–T007.01`, đối đáp tự nhiên vợ còn dưới bếp).
- *2. Thể loại / Safe zone:* Noir mở khung + đối đáp hài khô *tửu, sắc, yên, đổ* (`T005.03–T007`); không bi lụy hóa mở đầu, màn đen tựa `LÀM ĐĨ` sau `T004.01`.
- *3. Tâm lý, muốn/giấu & arc:* Huyền giai đoạn cuối bỡ ngỡ rồi vỡ òa tự thương thân (`T010.001–T010.002`, `T011.01`); Quý giữ mác mô phạm rồi thất thanh nghẹn ngào (`T005.06`, `T010.01`); Người kể lấm lét rủ đi chơi rồi trầm lại.
- *4. POV / trích lời trực tiếp:* **`T001`** (`NGƯỜI DẪN` trích nguyên văn lời Huyền, `[steady]`) · **`T005.03/05/07`** (đối đáp nhanh `NGƯỜI DẪN` ↔ `QUÝ`) · **Đảo đúng thứ tự `T011.01` (`HUYỀN` cảm ơn) → `T011.901` (`NGƯỜI DẪN` đặt cuốn nhật ký)**.
- *5. Bàn giao `06`/`06b` & nguồn WAV:* `24` file mới `ep01-full-rework-2027-01-02/` (`-18.0 LUFS`) + `4` tái dùng `sc01-regen-2026-12-29/` + `13` tái dùng `locked-2026-12-27/` *(chuẩn hóa toàn bộ `-18.0 LUFS` khi mix `vidkit`)*; `BGM-35`, `SFX-96`, `SFX-74`, `SFX-103`.
- **Diễn xuất:** Gặp lại phẳng sắc; flashback *tửu sắc yên đổ* tỉnh bơ; đoạn nhận ra nhau dâng nghẹn tiết chế, kết `T012` đặt câu hỏi *"vì sao nó hư?"*.
- **Âm thanh / nhịp cảnh:** Room tone phố đèn đỏ, hát xa qua vách, cửa mở, mũ rơi, chén đũa J-cut nhà người kể. *(Chữ gợi ý màn đen sau `T004.01`, chú thích góc màn hình tại `T007` — không đọc thành tiếng.)*

**`T001`** (`NGƯỜI DẪN` · nghỉ 1,00 s · `[steady]` · ghi chú `05`: *Mở khung* · tái dùng `locked-12-27` · `2.320 s` · *chuẩn hóa `-18.0 LUFS` khi mix `vidkit`*) -> `voice/locked-2026-12-27/NGUOI_DAN/T001_NGUOI_DAN_43fb58f006a6.wav`
```text
[steady] Đừng kết tội em khi chưa đọc hết.
```

**`T001.01`** (`NGƯỜI DẪN` · nghỉ 0,45 s · tái dùng `locked-12-27` · `2.560 s` · *chuẩn hóa `-18.0 LUFS` khi mix `vidkit`*) -> `voice/locked-2026-12-27/NGUOI_DAN/T001.01_NGUOI_DAN_7de702c98b68.wav`
```text
Đó là câu đầu tiên Huyền nói với chúng tôi.
```

**`T001.01.01`** (`NGƯỜI DẪN` · nghỉ 0,45 s · `[sober]` · mới `ep01-full` · `5.120 s` · `-18.2 LUFS` · `TP -1.8`) -> `voice/ep01-full-rework-2027-01-02/T001.01.01_NGUOI_DAN.wav`
```text
[sober] Trong căn phòng ngậm ánh đèn đỏ. Áo dài ôm eo. Son đỏ.
```

**`T001.01.02`** (`NGƯỜI DẪN` · nghỉ 0,45 s · `[measured]` · mới `ep01-full` · `3.760 s` · `-18.0 LUFS` · `TP -1.8`) -> `voice/ep01-full-rework-2027-01-02/T001.01.02_NGUOI_DAN.wav`
```text
[measured] Ánh mắt khô và thẳng đến mức Quý đánh rơi cả chiếc mũ.
```

**`T002`** (`NGƯỜI DẪN` · nghỉ 0,60 s · `[sober]` · mới `ep01-full` · `6.240 s` · `-18.0 LUFS` · `TP -1.8`) -> `voice/ep01-full-rework-2027-01-02/T002_NGUOI_DAN.wav`
```text
[sober] Đây là cuốn nhật ký của một cô gái nhà lành, viết khi cô ở trong một ngôi nhà nơi phố đèn đỏ.
```

**`T002.01`** (`NGƯỜI DẪN` · nghỉ 0,60 s · `[thoughtful]` · mới `ep01-full` · `6.160 s` · `-18.0 LUFS` · `TP -1.8`) -> `voice/ep01-full-rework-2027-01-02/T002.01_NGUOI_DAN.wav`
```text
[thoughtful] Đọc hết, bạn sẽ phải chọn: lỗi ở cô ấy, hay ở tất cả những người buộc cô ấy phải ngoan.
```

**`T003`** (`QUÝ` · nghỉ 0,60 s · `[hesitant]` · tái dùng `locked-12-27` · `0.800 s` · *chuẩn hóa `-18.0 LUFS` khi mix `vidkit`*) -> `voice/locked-2026-12-27/QUY/T003_QUY_7fa242ea3fbf.wav`
```text
[hesitant] Huyền?
```

**`T004`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[sober]` · tái dùng `locked-12-27` · `5.840 s` · *chuẩn hóa `-18.0 LUFS` khi mix `vidkit`*) -> `voice/locked-2026-12-27/NGUOI_DAN/T004_NGUOI_DAN_48361c6ad7d9.wav`
```text
[sober] Phải. Chính là Huyền. Con gái ông phán, Nàng Thơ của cả trường năm nào.
```

**`T004.01`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[steady]` · ghi chú `05`: *Gợi ý chữ nhỏ trên màn đen sau câu này: *LÀM ĐĨ · Vũ Trọng Phụng · Sông Hương 1936 · Mai Lĩnh 1939** · mới `ep01-full` · `3.440 s` · `-18.0 LUFS` · `TP -1.8` · `retried` · `STT: 1930↔một chín ba mươi (0 lỗi thật)`) -> `voice/ep01-full-rework-2027-01-02/T004.01_NGUOI_DAN.wav`
```text
[steady] Hà Nội những năm một chín ba mươi, thời Pháp thuộc.
```

**`T005`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[conversational]` · tái dùng `locked-12-27` · `7.840 s` · *chuẩn hóa `-18.0 LUFS` khi mix `vidkit`*) -> `voice/locked-2026-12-27/NGUOI_DAN/T005_NGUOI_DAN_e2196812fc84.wav`
```text
[conversational] Nhưng khoan đã. Muốn biết vì sao chúng tôi gặp lại Huyền ở nơi này, phải quay về một giờ trước. Khi ấy, Quý còn ngồi trong nhà tôi.
```

**`T005.01`** (`NGƯỜI DẪN` · nghỉ 0,65 s · tái dùng `locked-12-27` · `6.160 s` · *chuẩn hóa `-18.0 LUFS` khi mix `vidkit`*) -> `voice/locked-2026-12-27/NGUOI_DAN/T005.01_NGUOI_DAN_592719c4adfe.wav`
```text
Anh là bạn học cũ, nay dạy học tận thượng du, đã có vợ con, về Hà Nội ít hôm.
```

**`T005.02`** (`NGƯỜI DẪN` · nghỉ 0,55 s · `[conversational]` · mới `ep01-full` · `8.480 s` · `-18.1 LUFS` · `TP -1.8`) -> `voice/ep01-full-rework-2027-01-02/T005.02_NGUOI_DAN.wav`
```text
[conversational] Tôi bỏ học sớm, đi viết báo. Ăn cơm xong, vợ tôi còn lúi húi dưới bếp, tôi lấm lét nhìn trước nhìn sau rồi khẽ nháy Quý.
```

**`T005.03`** (`NGƯỜI DẪN` · nghỉ 0,35 s · `[mischievously]` · mới `ep01-full` · `0.720 s` · `-18.0 LUFS` · `TP -6.9`) -> `voice/ep01-full-rework-2027-01-02/T005.03_NGUOI_DAN.wav`
```text
[mischievously] Đi chơi nhé?
```

**`T005.04`** (`QUÝ` · nghỉ 0,40 s · `[curious]` · mới `ep01-full` · `3.360 s` · `-17.9 LUFS` · `TP -2.9`) -> `voice/ep01-full-rework-2027-01-02/T005.04_QUY.wav`
```text
[curious] Ừ, đi thì đi! Nhưng mà… đi đâu?
```

**`T005.05`** (`NGƯỜI DẪN` · nghỉ 0,45 s · `[dryly]` · mới `ep01-full` · `3.200 s` · `-18.2 LUFS` · `TP -1.7`) -> `voice/ep01-full-rework-2027-01-02/T005.05_NGUOI_DAN.wav`
```text
[dryly] Tửu, sắc, yên, và… đổ!
```

**`T005.06`** (`QUÝ` · nghỉ 0,50 s · `[confident]` · mới `ep01-full` · `6.320 s` · `-18.1 LUFS` · `TP -1.8`) -> `voice/ep01-full-rework-2027-01-02/T005.06_QUY.wav`
```text
[confident] Tối bất khả! Mày phải biết chứ, tao… hiện nay, ít ra tao cũng là một nhà mô phạm hẳn hoi rồi!
```

**`T005.07`** (`NGƯỜI DẪN` · nghỉ 0,55 s · `[sarcastic]` · mới `ep01-full` · `2.160 s` · `-18.0 LUFS` · `TP -1.8`) -> `voice/ep01-full-rework-2027-01-02/T005.07_NGUOI_DAN.wav`
```text
[sarcastic] Ông ghét nhất những quân đạo đức giả!
```

**`T007`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[dryly]` · ghi chú `05`: *Hài nhẹ · Gợi ý góc màn hình: *Tửu, sắc, yên, đổ = rượu, gái, thuốc phiện, cờ bạc** · mới `ep01-full` · `12.560 s` · `-18.0 LUFS` · `TP -1.8`) -> `voice/ep01-full-rework-2027-01-02/T007_NGUOI_DAN.wav`
```text
[dryly] Quý vênh mặt lên khinh bỉ tôi chứ không đáp. Ấy vậy mà rồi vẫn lẽo đẽo xuống bếp xin phép vợ tôi đi chơi phiếm, “vâng vâng” rõ ngoan trước lời dặn mười giờ về — xong là ra phố luôn.
```

**`T007.01`** (`NGƯỜI DẪN` · nghỉ 0,65 s · tái dùng `locked-12-27` · `5.280 s` · *chuẩn hóa `-18.0 LUFS` khi mix `vidkit`*) -> `voice/locked-2026-12-27/NGUOI_DAN/T007.01_NGUOI_DAN_4426348f1568.wav`
```text
Hai đứa đi qua mấy con phố tối, đến trước một ngôi nhà có ánh đèn đỏ hắt ra cửa.
```

**`T009`** (`NGƯỜI DẪN` · nghỉ 0,85 s · tái dùng `sc01-regen` · `6.080 s` · *chuẩn hóa `-18.0 LUFS` khi mix `vidkit`*) -> `voice/sc01-regen-2026-12-29/T009_NGUOI_DAN_5c854241eeda.wav`
```text
Bà chủ dẫn chúng tôi vào một căn phòng nhỏ rồi khép cửa. Then cửa cài lại sau lưng.
```

**`T009.01`** (`NGƯỜI DẪN` · nghỉ 0,85 s · tái dùng `sc01-regen` · `5.040 s` · *chuẩn hóa `-18.0 LUFS` khi mix `vidkit`*) -> `voice/sc01-regen-2026-12-29/T009.01_NGUOI_DAN_486f428fbe94.wav`
```text
Ánh đèn đỏ hắt lên tường. Khói thuốc lơ lửng. Rèm cửa lay nhẹ.
```

**`T009.02`** (`NGƯỜI DẪN` · nghỉ 0,85 s · tái dùng `locked-12-27` · `5.520 s` · *chuẩn hóa `-18.0 LUFS` khi mix `vidkit`*) -> `voice/locked-2026-12-27/NGUOI_DAN/T009.02_NGUOI_DAN_c9e12ddeb124.wav`
```text
Trên bàn có chai rượu, ba chiếc ly và một chiếc ghế trống. Chúng tôi ngồi chờ.
```

**`T009.025`** (`NGƯỜI DẪN` · nghỉ 0,85 s · tái dùng `sc01-regen` · `6.000 s` · *chuẩn hóa `-18.0 LUFS` khi mix `vidkit`*) -> `voice/sc01-regen-2026-12-29/T009.025_NGUOI_DAN_0443c8b4793a.wav`
```text
Từ phòng bên, tiếng hát và tiếng đàn vọng qua vách. Ngoài hiên, mưa rơi rất nhẹ.
```

**`T009.026`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[measured]` · tái dùng `locked-12-27` · `6.080 s` · *chuẩn hóa `-18.0 LUFS` khi mix `vidkit`*) -> `voice/locked-2026-12-27/NGUOI_DAN/T009.026_NGUOI_DAN_fa94f64e868a.wav`
```text
[measured] Rồi ngoài hành lang, tiếng guốc đi qua. Chậm dần… và dừng lại sau cánh cửa.
```

**`T009.026.901`** (`NGƯỜI DẪN` · nghỉ 0,65 s · ghi chú `05`: *Tả cảnh* · tái dùng `sc01-regen` · `6.320 s` · *chuẩn hóa `-18.0 LUFS` khi mix `vidkit`*) -> `voice/sc01-regen-2026-12-29/T009.026.901_NGUOI_DAN_f7fb58621f6d.wav`
```text
Quý giữ chặt vành mũ trên gối. Tôi rót rượu mà chưa uống. Hai người cùng nhìn cánh cửa khép.
```

**`T009.027`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[quietly]` · tái dùng `locked-12-27` · `3.840 s` · *chuẩn hóa `-18.0 LUFS` khi mix `vidkit`*) -> `voice/locked-2026-12-27/NGUOI_DAN/T009.027_NGUOI_DAN_c5321d8894b5.wav`
```text
[quietly] Cửa mở. Một người đàn bà mặc áo dài đỏ sẫm bước vào.
```

**`T009.028`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[measured]` · tái dùng `locked-12-27` · `6.320 s` · *chuẩn hóa `-18.0 LUFS` khi mix `vidkit`*) -> `voice/locked-2026-12-27/NGUOI_DAN/T009.028_NGUOI_DAN_825f5d366be5.wav`
```text
[measured] Mái tóc đen dài buông xuống vai. Môi tô son đỏ. Gương mặt phảng phất vẻ mệt mỏi.
```

**`T009.029`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[steady]` · tái dùng `locked-12-27` · `5.360 s` · *chuẩn hóa `-18.0 LUFS` khi mix `vidkit`*) -> `voice/locked-2026-12-27/NGUOI_DAN/T009.029_NGUOI_DAN_e17617246de3.wav`
```text
[steady] Quý vừa nhìn thấy đã đứng bật dậy. Chiếc mũ rơi xuống nền gạch. Anh không cúi nhặt.
```

**`T009.030`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[measured]` · mới `ep01-full` · `3.760 s` · `-18.0 LUFS` · `TP -1.8`) -> `voice/ep01-full-rework-2027-01-02/T009.030_NGUOI_DAN.wav`
```text
[measured] Chỉ nhìn người đàn bà ấy. Rồi khản cổ thất thanh.
```

**`T009.03`** (`QUÝ` · nghỉ 0,85 s · `[surprised]` · tái dùng `locked-12-27` · `0.720 s` · *chuẩn hóa `-18.0 LUFS` khi mix `vidkit`*) -> `voice/locked-2026-12-27/QUY/T009.03_QUY_a795ea57e820.wav`
```text
[surprised] Huyền!
```

**`T009.04`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[sober]` · mới `ep01-full` · `7.600 s` · `-17.9 LUFS` · `TP -1.8`) -> `voice/ep01-full-rework-2027-01-02/T009.04_NGUOI_DAN.wav`
```text
[sober] Huyền! Phải, chính là Huyền. Còn Huyền thì vẫn cứ bỡ ngỡ mãi, vì không nhớ được ra chúng tôi là ai.
```

**`T009.04.901`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[softly]` · ghi chú `05`: *Tả cảnh* · mới `ep01-full` · `4.640 s` · `-18.0 LUFS` · `TP -1.8`) -> `voice/ep01-full-rework-2027-01-02/T009.04.901_NGUOI_DAN.wav`
```text
[softly] Tôi khẽ lay vai Quý, rồi nhẹ nhàng gọi cô vào ngồi cho đỡ ngượng.
```

**`T010`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[warmly]` · mới `ep01-full` · `4.000 s` · `-17.8 LUFS` · `TP -2.4`) -> `voice/ep01-full-rework-2027-01-02/T010_NGUOI_DAN.wav`
```text
[warmly] Huyền ơi, em còn nhớ ra các anh không? Em vào hẳn đây đi.
```

**`T010.001`** (`HUYỀN` · nghỉ 0,65 s · `[hesitant]` · mới `ep01-full` · `1.600 s` · `-18.0 LUFS` · `TP -3.1`) -> `voice/ep01-full-rework-2027-01-02/T010.001_HUYEN.wav`
```text
[hesitant] Trông các anh quen lắm!
```

**`T010.901`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[thoughtful]` · ghi chú `05`: *Tả cảnh* · mới `ep01-full` · `13.520 s` · `-18.1 LUFS` · `TP -1.8`) -> `voice/ep01-full-rework-2027-01-02/T010.901_NGUOI_DAN.wav`
```text
[thoughtful] Tôi nhắc tên Quý, bạn học cũ năm nào, rồi buột miệng kể hồi ấy anh thương em lắm — mà chắc đến giờ vẫn còn thương. Huyền sực nhớ ra, cười tái nhợt, nói khẽ như đang tự thương thân.
```

**`T010.002`** (`HUYỀN` · nghỉ 0,85 s · `[quietly, weary]` · mới `ep01-full` · `11.120 s` · `-18.0 LUFS` · `TP -2.6`) -> `voice/ep01-full-rework-2027-01-02/T010.002_HUYEN.wav`
```text
[quietly, weary] Khổ quá! Cái thân đời em nào còn có ra gì mà vẫn cứ có người thương yêu em như thế! Người nào thương yêu em cũng chỉ làm cho em càng khổ tâm mà thôi.
```

**`T010.01`** (`QUÝ` · nghỉ 1,10 s · `[quietly, trembling]` · mới `ep01-full` · `5.200 s` · `-18.0 LUFS` · `TP -1.9`) -> `voice/ep01-full-rework-2027-01-02/T010.01_QUY.wav`
```text
[quietly, trembling] Tôi hỏng duyên phận đã đành, cớ sao người tôi yêu quý nhất đời lại cũng đến nỗi này được!
```

**`T011`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[quietly]` · mới `ep01-full` · `2.080 s` · `-18.0 LUFS` · `TP -1.8`) -> `voice/ep01-full-rework-2027-01-02/T011_NGUOI_DAN.wav`
```text
[quietly] Thế là Huyền cũng sụt sịt khóc.
```

**`T011.01`** (`HUYỀN` · nghỉ 1,00 s · `[quietly]` · mới `ep01-full` · `9.760 s` · `-18.0 LUFS` · `TP -2.6`) -> `voice/ep01-full-rework-2027-01-02/T011.01_HUYEN.wav`
```text
[quietly] Em cảm ơn anh… vâng, cảm ơn anh. Em chỉ biết có cảm ơn mà thôi, chứ cũng chả biết làm thế nào mà đáp lại tấm lòng quý hóa của anh cho được!
```

**`T011.901`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[measured]` · ghi chú `05`: *Tả cảnh* · mới `ep01-full` · `10.640 s` · `-18.2 LUFS` · `TP -1.8`) -> `voice/ep01-full-rework-2027-01-02/T011.901_NGUOI_DAN.wav`
```text
[measured] Cô lặng lẽ vào sau rèm một lát, rồi trở ra ngồi xuống chiếc ghế trống. Trước mặt tôi, cô đặt nhẹ một cuốn nhật ký đã sờn gáy, tay rời bìa vở rất chậm.
```

**`T012`** (`NGƯỜI DẪN` · nghỉ 1,40 s · `[measured] → [sober] → [quietly]` · mới `ep01-full` · `14.880 s` · `-18.0 LUFS` · `TP -1.8`) -> `voice/ep01-full-rework-2027-01-02/T012_NGUOI_DAN.wav`
```text
[measured] Cả câu chuyện đời cô nằm trong đó. Tại sao con gái một nhà tử tế lại đến nông nỗi này? Thiên hạ chỉ buông một chữ: “Tại nó hư.” [sober] Nhưng mà… vì sao nó hư? [quietly] Tôi mở trang đầu.
```

### `SC-02` — Câu hỏi không ai trả lời · `T012.902–T025.02` (`59` câu · đồng bộ `2027-01-02`)
**Cổng ngữ cảnh 5 lớp (`voice-director`):**
- *1. Không gian & mic:* Sân trường sáng thoáng (`T012.902–T020`) → nhà ông phán chiều (`T020.01–T021.08.10`) → vườn chuồng gà buổi sáng (`T021.08.11–19`) → mâm cỗ giỗ đông họ hàng (`T021.08.20–25`) → buồng tối đèn dầu `[KHÔNG HÀI]` (`T021.08.26–28`) → chiều khâu áo (`T021.09–T025.02`).
- *2. Thể loại / Safe zone:* Hoài niệm học trò → ngây thơ buồn cười tuổi thơ (`T021–T021.08.25`) → **`[KHÔNG HÀI]` tuyệt đối tại `T021.08.26–T021.08.28`** (trận đòn xe điếu, 0 tag hài/mỉa!) → lắng lạnh sắc gọn (`T024.02–T025.02`).
- *3. Tâm lý, muốn/giấu & arc:* Huyền từ bé xíu hồn nhiên hỏi dồn → sững sợ oán cha sau trận đòn đầu đời (`T021.08.28`) → tuổi lớn hơn vẫn bị chặn (`T021.09–T024`). Thêm `4` vai phụ mới: `CÔ EM`, `VÚ GIÀ` (`PA-A`), `CÔ GIÁO`, `CẢ NHÀ` (3 lớp).
- *4. POV / trích lời trực tiếp:* Bám sát nguyên tác (bỏ `6` câu bình hiện đại cũ `T024.01`, `T024.03–T024.07`), giữ `T020.02` trích nhật ký *ông Phán* và `T024.02` *công dung ngôn hạnh* gọn.
- *5. Bàn giao `06`/`06b` & nguồn WAV:* `44` file mới `ep01-full-rework-2027-01-02/` (`-18.0 LUFS`) + `3` tái dùng `sc02-regen-2026-12-30/` + `12` tái dùng `locked-2026-12-27/` *(chuẩn hóa toàn bộ `-18.0 LUFS` khi mix `vidkit`)*; `BGM-36` sân trường, tiếng gà vườn, chén đũa giỗ, bóng cửa xe điếu `[KHÔNG HÀI]`, đồng hồ `SFX-32`.
- **Diễn xuất:** Tách rõ trẻ thơ (`HUYỀN` ngây thơ), `CÔ EM` lém lỉnh, `VÚ GIÀ` trầm khàn `PA-A` làu nhàu, `CẢ NHÀ` đồng thanh `3` lớp đanh gọn; hạ phẳng tuyệt đối tại `T021.08.26–28`.
- **Âm thanh / nhịp cảnh:** Trống trường, chuồng gà/vải phơi, cỗ giỗ sững lặng, đèn dầu buồng tối xe điếu chạm gỗ xa nhịp, kéo cắt chỉ & cửa buồng khép.

**`T012.902`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[measured]` · ghi chú `05`: *Chuyển cảnh văn học* · tái dùng `locked-12-27` · `9.040 s` · *chuẩn hóa `-18.0 LUFS` khi mix `vidkit`*) -> `voice/locked-2026-12-27/NGUOI_DAN/T012.902_NGUOI_DAN_2c8d7cfb7aaf.wav`
```text
[measured] Trang giấy trắng mở ra. Tiếng hát qua vách xa dần. Thay vào đó là tiếng trống trường, tiếng ve, và nắng sớm trên sân gạch.
```

**`T016`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[warmly]` · ghi chú `05`: *Tả cảnh* · tái dùng `sc02-regen` · `7.440 s` · *chuẩn hóa `-18.0 LUFS` khi mix `vidkit`*) -> `voice/sc02-regen-2026-12-30/T016_NGUOI_DAN_05efc5181ab3.wav`
```text
[warmly] Huyền mười sáu tuổi, áo dài trắng, tóc đen dài xõa xuống lưng, cặp sách ôm trước ngực như một tấm khiên.
```

**`T016.01`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[warmly]` · mới `ep01-full` · `10.560 s` · `-18.0 LUFS` · `TP -1.8`) -> `voice/ep01-full-rework-2027-01-02/T016.01_NGUOI_DAN.wav`
```text
[warmly] Nó đẹp, ngoan, đứng đắn, con nhà lương thiện, con một ông phán, cháu một ông đốc tờ… Chúng tôi đã ngầm tôn Huyền là một nữ lang hoàn toàn…
```

**`T017`** (`NGƯỜI DẪN` · nghỉ 0,45 s · `[conversational]` · ghi chú `05`: *Hài nhẹ* · tái dùng `locked-12-27` · `6.160 s` · *chuẩn hóa `-18.0 LUFS` khi mix `vidkit`*) -> `voice/locked-2026-12-27/NGUOI_DAN/T017_NGUOI_DAN_1b26218927d1.wav`
```text
[conversational] Cả lớp năm ấy có một quy luật ngầm: Huyền cứ ngẩng lên là mấy ông bàn sau tự động biến thành thi sĩ.
```

**`T017.01`** (`NGƯỜI DẪN` · nghỉ 0,55 s · `[dryly]` · mới `ep01-full` · `3.440 s` · `-17.9 LUFS` · `TP -1.8`) -> `voice/ep01-full-rework-2027-01-02/T017.01_NGUOI_DAN.wav`
```text
[dryly] Chép bài thì ít. Làm thơ tặng Huyền thì nhiều.
```

**`T018`** (`QUÝ` · nghỉ 0,45 s · `[confident]` · ghi chú `05`: *Bài thơ tám khổ* · tái dùng `locked-12-27` · `3.520 s` · *chuẩn hóa `-18.0 LUFS` khi mix `vidkit`*) -> `voice/locked-2026-12-27/QUY/T018_QUY_6cfec41abe59.wav`
```text
[confident] Mày thấy không, tao mới làm tặng cô ấy bài thơ tám khổ.
```

**`T019`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[dryly]` · mới `ep01-full` · `10.000 s` · `-17.9 LUFS` · `TP -1.8`) -> `voice/ep01-full-rework-2027-01-02/T019_NGUOI_DAN.wav`
```text
[dryly] Bài thơ tám khổ ấy Quý cất kỹ tới tận cuối năm, không dám đưa. Cứ lẩm nhẩm mong người ta hiểu lòng — mà người ta còn chưa biết mình tồn tại.
```

**`T020`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[warmly] → [sober]` · tái dùng `locked-12-27` · `8.560 s` · *chuẩn hóa `-18.0 LUFS` khi mix `vidkit`*) -> `voice/locked-2026-12-27/NGUOI_DAN/T020_NGUOI_DAN_bd32b7351328.wav`
```text
[warmly] Cả trường giữ hình ảnh Huyền y như thế: gọn gàng, sạch sẽ, không một vết xước. [sober] Cho tới khi cô tan học và bước chân về nhà.
```

**`T020.901`** (`NGƯỜI DẪN` · nghỉ 0,65 s · ghi chú `05`: *Tả cảnh* · tái dùng `locked-12-27` · `8.160 s` · *chuẩn hóa `-18.0 LUFS` khi mix `vidkit`*) -> `voice/locked-2026-12-27/NGUOI_DAN/T020.901_NGUOI_DAN_12a39af10733.wav`
```text
Nhà ông phán có đèn điện sáng trưng, đồ gỗ Tây bóng loáng. Khá giả và tân thời bên ngoài, cổ hủ bên trong.
```

**`T020.01`** (`NGƯỜI DẪN` · nghỉ 0,45 s · `[dryly]` · ghi chú `05`: *Hài khô* · tái dùng `locked-12-27` · `7.520 s` · *chuẩn hóa `-18.0 LUFS` khi mix `vidkit`*) -> `voice/locked-2026-12-27/NGUOI_DAN/T020.01_NGUOI_DAN_e37ada686103.wav`
```text
[dryly] Mở cửa nhà ra, thứ đầu tiên đập vào mắt không phải sự bình yên — mà là bộ vét thẳng tắp như thước kẻ của cha cô.
```

**`T020.02`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[measured]` · mới `ep01-full` · `12.800 s` · `-18.1 LUFS` · `TP -1.8`) -> `voice/ep01-full-rework-2027-01-02/T020.02_NGUOI_DAN.wav`
```text
[measured] Trong nhật ký, Huyền kể: Thầy em mỗi ngày bốn buổi chễm chệ trên chiếc xe nhà sơn đen từ nhà ra đi hoặc từ sở về nhà, và mỗi khi nói đến thầy em, ai cũng gọi là “ông Phán”.
```

**`T020.04`** (`NGƯỜI DẪN` · nghỉ 0,65 s · tái dùng `sc02-regen` · `13.600 s` · *chuẩn hóa `-18.0 LUFS` khi mix `vidkit`*) -> `voice/sc02-regen-2026-12-30/T020.04_NGUOI_DAN_23fa26a3e653.wav`
```text
Huyền lớn lên trong ngôi nhà ấy. Ban ngày, cô học cách làm một đứa con gái ngoan. Tối về, cha mẹ đóng cửa buồng, còn cô nằm nghe tiếng đồng hồ quả lắc ngoài phòng khách. Không ai thấy có gì cần phải giải thích.
```

**`T020.05`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[thoughtful]` · mới `ep01-full` · `17.280 s` · `-18.1 LUFS` · `TP -1.8`) -> `voice/ep01-full-rework-2027-01-02/T020.05_NGUOI_DAN.wav`
```text
[thoughtful] Nhưng tuổi dậy thì không chịu yên như thế. Càng lớn, Huyền càng nhận ra người lớn có một đời sống khác sau cánh cửa buồng. Ai cũng biết, chỉ riêng cô là không được hỏi. Thắc mắc ấy thật ra đã nhen từ hồi cô còn bé xíu, khi mẹ cô sắp sinh thêm em.
```

**`T021`** (`NGƯỜI DẪN` · nghỉ 0,55 s · `[warmly]` · mới `ep01-full` · `6.880 s` · `-18.0 LUFS` · `TP -1.8`) -> `voice/ep01-full-rework-2027-01-02/T021_NGUOI_DAN.wav`
```text
[warmly] Hồi còn thơ, thấy bụng mẹ mỗi ngày một to, lại nghe bàn chuyện vào nhà thương, Huyền ngây thơ hỏi ngay.
```

**`T021.01`** (`HUYỀN` · nghỉ 0,40 s · `[curious]` · mới `ep01-full` · `2.960 s` · `-18.1 LUFS` · `TP -1.8`) -> `voice/ep01-full-rework-2027-01-02/T021.01_HUYEN.wav`
```text
[curious] Me ơi, sao bụng me lại to thế?
```

**`T021.02`** (`NGƯỜI DẪN` · nghỉ 0,35 s · `[softly]` · mới `ep01-full` · `4.560 s` · `-18.0 LUFS` · `TP -1.8`) -> `voice/ep01-full-rework-2027-01-02/T021.02_NGUOI_DAN.wav`
```text
[softly] Me em gọi em lại gần, hiền từ xoa đầu em, khẽ đáp:
```

**`T021.03`** (`MẸ HUYỀN` · nghỉ 0,45 s · `[warmly]` · mới `ep01-full` · `3.200 s` · `-17.9 LUFS` · `TP -3.9`) -> `voice/ep01-full-rework-2027-01-02/T021.03_ME_HUYEN.wav`
```text
[warmly] Vì chị Huyền sắp có em bé nữa đấy, chị Huyền ạ.
```

**`T021.04`** (`HUYỀN` · nghỉ 0,40 s · `[curious]` · mới `ep01-full` · `2.240 s` · `-18.0 LUFS` · `TP -3.5`) -> `voice/ep01-full-rework-2027-01-02/T021.04_HUYEN.wav`
```text
[curious] Me có gãy tay đâu mà đi nhà thương?
```

**`T021.05`** (`MẸ HUYỀN` · nghỉ 0,45 s · `[warmly]` · mới `ep01-full` · `2.720 s` · `-18.0 LUFS` · `TP -5.4`) -> `voice/ep01-full-rework-2027-01-02/T021.05_ME_HUYEN.wav`
```text
[warmly] Vào nhà thương để đẻ em bé, chị Huyền à.
```

**`T021.06`** (`HUYỀN` · nghỉ 0,35 s · `[curious]` · mới `ep01-full` · `0.960 s` · `-18.0 LUFS` · `TP -5.2`) -> `voice/ep01-full-rework-2027-01-02/T021.06_HUYEN.wav`
```text
[curious] Em bé ở đâu?
```

**`T021.07`** (`MẸ HUYỀN` · nghỉ 0,45 s · `[softly]` · mới `ep01-full` · `1.440 s` · `-18.0 LUFS` · `TP -6.1`) -> `voice/ep01-full-rework-2027-01-02/T021.07_ME_HUYEN.wav`
```text
[softly] Ở trong bụng me đây.
```

**`T021.08`** (`NGƯỜI DẪN` · nghỉ 0,50 s · `[dryly]` · mới `ep01-full` · `9.600 s` · `-18.1 LUFS` · `TP -1.8`) -> `voice/ep01-full-rework-2027-01-02/T021.08_NGUOI_DAN.wav`
```text
[dryly] Em càng kinh ngạc. Em cho là người lớn nói dối em — vì bất cứ lúc nào, bất cứ việc gì, người lớn cũng chỉ nói dối. Em bèn nói gọn:
```

**`T021.08.1`** (`HUYỀN` · nghỉ 0,35 s · `[flatly]` · mới `ep01-full` · `0.880 s` · `-18.0 LUFS` · `TP -3.1`) -> `voice/ep01-full-rework-2027-01-02/T021.08.1_HUYEN.wav`
```text
[flatly] Chỉ dối!
```

**`T021.08.2`** (`CÔ EM *(em gái cha)*` · nghỉ 0,45 s · `[conversational]` · mới `ep01-full` · `2.240 s` · `-18.0 LUFS` · `TP -3.2`) -> `voice/ep01-full-rework-2027-01-02/T021.08.2_CO_EM.wav`
```text
[conversational] Thật đấy, em bé trong bụng me ấy.
```

**`T021.08.3`** (`HUYỀN` · nghỉ 0,40 s · `[curious]` · mới `ep01-full` · `2.640 s` · `-18.0 LUFS` · `TP -3.0`) -> `voice/ep01-full-rework-2027-01-02/T021.08.3_HUYEN.wav`
```text
[curious] Thế nó bú vào đâu? Sao không thấy nó khóc?
```

**`T021.08.4`** (`MẸ HUYỀN` · nghỉ 0,40 s · `[conversational]` · mới `ep01-full` · `1.680 s` · `-17.9 LUFS` · `TP -7.1`) -> `voice/ep01-full-rework-2027-01-02/T021.08.4_ME_HUYEN.wav`
```text
[conversational] Đẻ xong nó mới bú chứ!
```

**`T021.08.5`** (`HUYỀN` · nghỉ 0,40 s · `[curious]` · mới `ep01-full` · `1.840 s` · `-18.0 LUFS` · `TP -2.3`) -> `voice/ep01-full-rework-2027-01-02/T021.08.5_HUYEN.wav`
```text
[curious] Thế đẻ ra bằng chỗ nào?
```

**`T021.08.6`** (`NGƯỜI DẪN` · nghỉ 0,35 s · `[dryly]` · mới `ep01-full` · `2.960 s` · `-18.0 LUFS` · `TP -1.8`) -> `voice/ep01-full-rework-2027-01-02/T021.08.6_NGUOI_DAN.wav`
```text
[dryly] Đến đây mẹ nín. Cô em cười mà bảo:
```

**`T021.08.7`** (`CÔ EM` · nghỉ 0,45 s · `[mischievously]` · mới `ep01-full` · `1.120 s` · `-18.2 LUFS` · `TP -1.8`) -> `voice/ep01-full-rework-2027-01-02/T021.08.7_CO_EM.wav`
```text
[mischievously] Đẻ ra đằng nách.
```

**`T021.08.8`** (`HUYỀN` · nghỉ 0,40 s · `[curious]` · mới `ep01-full` · `1.520 s` · `-18.0 LUFS` · `TP -3.4`) -> `voice/ep01-full-rework-2027-01-02/T021.08.8_HUYEN.wav`
```text
[curious] Làm thế nào thì có con?
```

**`T021.08.9`** (`NGƯỜI DẪN` · nghỉ 0,35 s · `[sober]` · mới `ep01-full` · `3.280 s` · `-18.0 LUFS` · `TP -1.8`) -> `voice/ep01-full-rework-2027-01-02/T021.08.9_NGUOI_DAN.wav`
```text
[sober] Mẹ chưa kịp đáp, thầy em đã sa sầm nét mặt:
```

**`T021.08.10`** (`CHA HUYỀN` · nghỉ 0,70 s · `[stern]` · mới `ep01-full` · `3.040 s` · `-17.9 LUFS` · `TP -1.8`) -> `voice/ep01-full-rework-2027-01-02/T021.08.10_CHA_HUYEN.wav`
```text
[stern] Thế mà cũng nói mãi được! Đi chơi! Đi ngay!
```

**`T021.08.11`** (`NGƯỜI DẪN` · nghỉ 0,55 s · `[conversational]` · mới `ep01-full` · `16.720 s` · `-18.0 LUFS` · `TP -1.8`) -> `voice/ep01-full-rework-2027-01-02/T021.08.11_NGUOI_DAN.wav`
```text
[conversational] Sự sợ hãi không làm em bớt tò mò. Ít lâu sau, ra vườn sau chơi, Huyền tình cờ xem được con gà mái đẻ trứng. Thấy vú già vào phơi quần áo, em phô ngay chuyện — thì bị mắng là cứ xem gà đẻ rồi lang ben ăn mặt. Rồi vú già làu nhàu:
```

**`T021.08.12`** (`VÚ GIÀ` · nghỉ 0,45 s · `[flatly]` · mới `ep01-full` · `5.268 s` · `-18.0 LUFS` · `TP -4.0` · `PA-A post_fx`) -> `voice/ep01-full-rework-2027-01-02/T021.08.12_VU_GIA.wav`
```text
[flatly] Nó ăn no thì đẻ chứ làm sao nữa! Nó đẻ đằng đít chứ còn đằng nào nữa!
```

**`T021.08.13`** (`HUYỀN` · nghỉ 0,40 s · `[curious]` · mới `ep01-full` · `2.960 s` · `-18.0 LUFS` · `TP -3.3`) -> `voice/ep01-full-rework-2027-01-02/T021.08.13_HUYEN.wav`
```text
[curious] Sao nó không đẻ gà con mà lại đẻ trứng?
```

**`T021.08.14`** (`VÚ GIÀ` · nghỉ 0,40 s · `[flatly]` · mới `ep01-full` · `3.165 s` · `-18.0 LUFS` · `TP -3.0` · `PA-A post_fx`) -> `voice/ep01-full-rework-2027-01-02/T021.08.14_VU_GIA.wav`
```text
[flatly] Đẻ trứng rồi trứng mới nở ra gà con.
```

**`T021.08.15`** (`HUYỀN` · nghỉ 0,35 s · `[curious]` · mới `ep01-full` · `2.320 s` · `-18.0 LUFS` · `TP -3.6`) -> `voice/ep01-full-rework-2027-01-02/T021.08.15_HUYEN.wav`
```text
[curious] Thế me cũng đẻ ra trứng như gà à?
```

**`T021.08.16`** (`VÚ GIÀ` · nghỉ 0,30 s · `[flatly]` · mới `ep01-full` · `0.672 s` · `-17.9 LUFS` · `TP -7.6` · `PA-A post_fx` · `retried`) -> `voice/ep01-full-rework-2027-01-02/T021.08.16_VU_GIA.wav`
```text
[flatly] Ừ!
```

**`T021.08.17`** (`HUYỀN` · nghỉ 0,40 s · `[curious]` · mới `ep01-full` · `2.640 s` · `-18.0 LUFS` · `TP -3.1`) -> `voice/ep01-full-rework-2027-01-02/T021.08.17_HUYEN.wav`
```text
[curious] Thế me đẻ đằng nào? Có như gà không?
```

**`T021.08.18`** (`VÚ GIÀ` · nghỉ 0,55 s · `[tired, flat]` · mới `ep01-full` · `4.669 s` · `-18.0 LUFS` · `TP -3.1` · `PA-A post_fx`) -> `voice/ep01-full-rework-2027-01-02/T021.08.18_VU_GIA.wav`
```text
[tired, flat] Me đẻ đằng bụng. Thôi, đi chơi, hỏi ít chứ!
```

**`T021.08.19`** (`NGƯỜI DẪN` · nghỉ 0,60 s · `[measured]` · mới `ep01-full` · `11.600 s` · `-18.2 LUFS` · `TP -1.8`) -> `voice/ep01-full-rework-2027-01-02/T021.08.19_NGUOI_DAN.wav`
```text
[measured] Thế là từ đấy, em bắt đầu không tin lời mẹ nữa — chỉ còn yên trí rằng muốn đẻ con thì cứ việc ăn cho rõ no. Và do sự ấy, em đã bị một trận đòn nhục nhã.
```

**`T021.08.20`** (`NGƯỜI DẪN` · nghỉ 0,55 s · `[conversational]` · mới `ep01-full` · `13.120 s` · `-18.1 LUFS` · `TP -1.8`) -> `voice/ep01-full-rework-2027-01-02/T021.08.20_NGUOI_DAN.wav`
```text
[conversational] Bữa giỗ họ hàng đông lắm. Dưới bếp, Huyền nghe chị phô với anh rằng cô giáo trẻ đẹp kia từng chửa hoang một lần — em chẳng hiểu chữ hoang, chỉ biết cô ấy đã đẻ. Đến lúc ăn cỗ, cô giáo cười bảo:
```

**`T021.08.21`** (`CÔ GIÁO` · nghỉ 0,45 s · `[warmly]` · mới `ep01-full` · `3.920 s` · `-18.0 LUFS` · `TP -3.6`) -> `voice/ep01-full-rework-2027-01-02/T021.08.21_CO_GIAO.wav`
```text
[warmly] Đĩa nộm ngon lắm, lúc nãy ở dưới bếp tôi đã ăn vụng mãi.
```

**`T021.08.22`** (`HUYỀN` · nghỉ 0,50 s · `[curious]` · mới `ep01-full` · `4.240 s` · `-18.0 LUFS` · `TP -2.0`) -> `voice/ep01-full-rework-2027-01-02/T021.08.22_HUYEN.wav`
```text
[curious] Dì ăn vụng thế, nhỡ quá no mà đẻ em bé thì xấu lắm.
```

**`T021.08.23`** (`NGƯỜI DẪN` · nghỉ 0,45 s · `[dryly]` · mới `ep01-full` · `4.960 s` · `-17.8 LUFS` · `TP -1.8`) -> `voice/ep01-full-rework-2027-01-02/T021.08.23_NGUOI_DAN.wav`
```text
[dryly] Cô giáo đỏ cả mặt. Thấy chị tủm tỉm cười, Huyền ngây thơ nói tiếp:
```

**`T021.08.24`** (`HUYỀN` · nghỉ 0,40 s · `[conversational]` · mới `ep01-full` · `3.440 s` · `-18.0 LUFS` · `TP -2.8`) -> `voice/ep01-full-rework-2027-01-02/T021.08.24_HUYEN.wav`
```text
[conversational] Nay mai me cháu cũng đẻ, mà chắc là đẻ ra trứng.
```

**`T021.08.25`** (`CẢ NHÀ` · nghỉ 0,65 s · `[stern]` · mới `ep01-full` · `2.400 s` · `-18.0 LUFS` · `TP -3.8` · `ENSEMBLE 3 lớp`) -> `voice/ep01-full-rework-2027-01-02/T021.08.25_CA_NHA.wav`
```text
[stern] Câm ngay! Rõ con nhà vô phúc!
```

**`T021.08.26`** (`NGƯỜI DẪN` · nghỉ 0,70 s · `[sober]` · ghi chú `05`: *KHÔNG HÀI* · mới `ep01-full` · `10.560 s` · `-18.0 LUFS` · `TP -1.8`) -> `voice/ep01-full-rework-2027-01-02/T021.08.26_NGUOI_DAN.wav`
```text
[sober] Tối hôm ấy, thầy em bắt em lên giường nằm, cầm xe điếu, bảo từ rày không được nói láo như thế, và vụt em mười cái. Mỗi lần vụt lại điểm một câu:
```

**`T021.08.27`** (`CHA HUYỀN` · nghỉ 0,80 s · `[stern]` · ghi chú `05`: *KHÔNG HÀI* · mới `ep01-full` · `1.040 s` · `-18.0 LUFS` · `TP -4.1`) -> `voice/ep01-full-rework-2027-01-02/T021.08.27_CHA_HUYEN.wav`
```text
[stern] Mày nhớ chưa?
```

**`T021.08.28`** (`NGƯỜI DẪN` · nghỉ 0,90 s · `[flatly]` · ghi chú `05`: *KHÔNG HÀI* · mới `ep01-full` · `16.640 s` · `-18.1 LUFS` · `TP -1.8`) -> `voice/ep01-full-rework-2027-01-02/T021.08.28_NGUOI_DAN.wav`
```text
[flatly] Cố nhiên em nhớ trận đòn ấy mãi đến bây giờ. Vì đó là lần đầu thầy em đánh em, và cũng là lần đầu em phải oán ghét thầy em. Em chỉ còn sợ mà thôi, chứ không thể nào yêu thầy em như xưa được nữa. Lúc phải đòn, em muốn cãi, lại cấm cả khóc nữa.
```

**`T021.09`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[measured]` · mới `ep01-full` · `19.280 s` · `-18.1 LUFS` · `TP -1.8`) -> `voice/ep01-full-rework-2027-01-02/T021.09_NGUOI_DAN.wav`
```text
[measured] Lúc còn bé, mẹ còn xoa đầu mà dỗ dành qua chuyện. Đến khi Huyền lớn hơn, cũng câu hỏi ấy mà chẳng còn ai chịu cười hiền nữa. Một buổi chiều khác, nghe cô ngập ngừng hỏi chuyện vợ chồng sau cánh cửa buồng, mũi kim trên tay mẹ khựng hẳn lại. Bà vẫn cúi gằm, không ngẩng lên nhìn con.
```

**`T022`** (`MẸ HUYỀN` · nghỉ 0,45 s · `[flustered]` · tái dùng `locked-12-27` · `2.480 s` · *chuẩn hóa `-18.0 LUFS` khi mix `vidkit`*) -> `voice/locked-2026-12-27/ME_HUYEN/T022_ME_HUYEN_ddac003db9eb.wav`
```text
[flustered] Con gái con đứa! Hỏi những chuyện ấy làm gì?
```

**`T023`** (`HUYỀN` · nghỉ 0,45 s · `[hesitant]` · tái dùng `locked-12-27` · `4.720 s` · *chuẩn hóa `-18.0 LUFS` khi mix `vidkit`*) -> `voice/locked-2026-12-27/HUYEN/T023_HUYEN_e803e312b9d2.wav`
```text
[hesitant] Con chỉ muốn biết thôi… Sao ai cũng biết mà chẳng ai chịu nói?
```

**`T024`** (`MẸ HUYỀN` · nghỉ 0,65 s · `[clipped]` · tái dùng `locked-12-27` · `2.640 s` · *chuẩn hóa `-18.0 LUFS` khi mix `vidkit`*) -> `voice/locked-2026-12-27/ME_HUYEN/T024_ME_HUYEN_59ce57da64d9.wav`
```text
[clipped] Bao giờ lấy chồng khắc rõ. Vào buồng học bài!
```

**`T024.901`** (`NGƯỜI DẪN` · nghỉ 0,65 s · ghi chú `05`: *Tả cảnh* · tái dùng `locked-12-27` · `4.400 s` · *chuẩn hóa `-18.0 LUFS` khi mix `vidkit`*) -> `voice/locked-2026-12-27/NGUOI_DAN/T024.901_NGUOI_DAN_65d1adccd838.wav`
```text
Cửa buồng khép lại trước mặt Huyền. Tiếng cắt chỉ của mẹ cũng im bặt.
```

**`T024.02`** (`NGƯỜI DẪN` · nghỉ 0,55 s · `[sarcastic]` · ghi chú `05`: *Mỉa mai gọn* · tái dùng `locked-12-27` · `7.680 s` · *chuẩn hóa `-18.0 LUFS` khi mix `vidkit`*) -> `voice/locked-2026-12-27/NGUOI_DAN/T024.02_NGUOI_DAN_ba90051f3af6.wav`
```text
[sarcastic] Công, dung, ngôn, hạnh nghe rất sang; nói trắng ra là phải đẹp, phải khéo, phải ít nói, phải biết nhường.
```

**`T025`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[sober]` · mới `ep01-full` · `17.360 s` · `-18.1 LUFS` · `TP -1.8`) -> `voice/ep01-full-rework-2027-01-02/T025_NGUOI_DAN.wav`
```text
[sober] Họ gọi tò mò là hư, gọi im lặng là ngoan. “Khắc rõ” nghe như lời dạy, thật ra là cách người lớn trốn một câu hỏi khó. Còn đứa trẻ thì chỉ học được hai điều: cơ thể mình là chuyện đáng xấu hổ, và câu trả lời phải tự đi nhặt ngoài đường.
```

**`T025.01`** (`NGƯỜI DẪN` · nghỉ 0,55 s · `[dryly]` · ghi chú `05`: *Chuyển cảnh* · tái dùng `locked-12-27` · `3.840 s` · *chuẩn hóa `-18.0 LUFS` khi mix `vidkit`*) -> `voice/locked-2026-12-27/NGUOI_DAN/T025.01_NGUOI_DAN_0bf5a5efb37a.wav`
```text
[dryly] Vài tháng sau, Huyền lại làm một chuyện khiến cả nhà nổi sóng.
```

**`T025.02`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[steady]` · ghi chú `05`: *Điểm nhấn cuối cảnh* · tái dùng `sc02-regen` · `9.280 s` · *chuẩn hóa `-18.0 LUFS` khi mix `vidkit`*) -> `voice/sc02-regen-2026-12-30/T025.02_NGUOI_DAN_f73af86fdbd3.wav`
```text
[steady] Lần này không phải bằng một câu hỏi… chỉ bằng một thứ rất nhỏ cô mặc trên người, nhỏ đến mức cha cô nhìn thấy là gọi thẳng con gái mình là đồ đĩ.
```

### `SC-03` — Cái quần trắng · `T025.902–T035.03` (`20` câu · đồng bộ `2027-01-02`)
**Cổng ngữ cảnh 5 lớp (`voice-director`):**
- *1. Không gian & mic:* Phòng khách nhà ông phán chiều nắng xiên (đối chất cứng, không gào rè) → phố Hà Nội 1930 (bỏ hoàn toàn ẩn dụ điện thoại / hội đồng đạo đức hiện đại).
- *2. Thể loại / Safe zone:* Bi kịch nhỏ gia đình → mỉa gọn lối gắn đạo đức vào màu quần (`T034.05–T034.08`) → lắng lại trích nhật ký nguyên tác **`T035.02.1`** về nguồn gốc hai chữ *tân thời*.
- *3. Tâm lý, muốn/giấu & arc:* Cha gia trưởng giữ thể diện bằng uy quyền lạnh; Mẹ lo sợ hàng xóm; Huyền đáp lễ phép (`T031.01`: *"Thưa thầy, gọi con ạ?"*) rồi lặng lẽ giữ chiếc quần trắng.
- *4. POV / trích lời trực tiếp:* Bỏ `7` câu bình hiện đại (`T034.02`, `T034.03`, `T034.04.901`, `T034.04`, `T034.09`, `T034.10`, `T034.11`); bổ sung `T035.02.1` trích thẳng tự thuật Huyền trong nhật ký.
- *5. Bàn giao `06`/`06b` & nguồn WAV:* `2` file mới `ep01-full-rework-2027-01-02/` (`T031.01`, `T035.02.1`, `-18.0 LUFS`) + `18` tái dùng `locked-2026-12-27/` *(chuẩn hóa toàn bộ `-18.0 LUFS` khi mix `vidkit`)*; **bỏ `BGM-57` (Gen Z)** khỏi Tập 1 đầy đủ, `100%` không khí 1930s.
- **Diễn xuất:** Đứt nhịp ở `T031`, lạnh sắc `T033`, trang trọng phẳng lắng ở `T035.02.1` và ấm nhẹ ở `T035.03` (áo trắng, đôi giày cao gót đầu tiên).
- **Âm thanh / nhịp cảnh:** Cắt nền ở `T031` để đồng hồ `SFX-32` gánh khoảng lặng; bỏ `SC03-KF06f/g` & `SFX-116` điện thoại khỏi Tập 1 đầy đủ.

**`T025.902`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[measured]` · ghi chú `05`: *Chuyển cảnh văn học* · tái dùng `locked-12-27` · `11.040 s` · *chuẩn hóa `-18.0 LUFS` khi mix `vidkit`*) -> `voice/locked-2026-12-27/NGUOI_DAN/T025.902_NGUOI_DAN_b98d89779f30.wav`
```text
[measured] Tiếng trống tan trường tắt sau lưng. Con phố nhỏ dần. Rồi chỉ còn tiếng đồng hồ quả lắc trong nhà ông phán, đều đều như đếm từng ngày con gái lớn lên.
```

**`T030`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[thoughtful] → [mischievously]` · ghi chú `05`: *Tả cảnh* · tái dùng `locked-12-27` · `17.040 s` · *chuẩn hóa `-18.0 LUFS` khi mix `vidkit`*) -> `voice/locked-2026-12-27/NGUOI_DAN/T030_NGUOI_DAN_6c0fb1cd4a26.wav`
```text
[thoughtful] Vài tháng sau, vào một buổi chiều yên ả, nắng nghiêng qua khung cửa, tiếng đồng hồ quả lắc đều đều trong phòng khách. Huyền ôm cặp đi ngang qua cha, dáng vẻ chẳng có gì khác mọi ngày. [mischievously] À, chỉ trừ một chuyện nhỏ. Hôm ấy, cô mặc quần trắng thay vì quần thâm.
```

**`T030.01`** (`NGƯỜI DẪN` · nghỉ 0,50 s · `[dryly]` · ghi chú `05`: *Hài nhẹ* · tái dùng `locked-12-27` · `10.800 s` · *chuẩn hóa `-18.0 LUFS` khi mix `vidkit`*) -> `voice/locked-2026-12-27/NGUOI_DAN/T030.01_NGUOI_DAN_2d6b2ebe0e90.wav`
```text
[dryly] Với Huyền, đó chỉ là một chiếc quần hợp mốt. Nhưng với cha cô, hình như cả nền nếp gia phong đang gặp nguy hiểm. Ông đặt tờ báo xuống, trừng mắt nhìn con gái.
```

**`T031`** (`CHA HUYỀN` · nghỉ 0,45 s · `[stern]` · tái dùng `locked-12-27` · `1.360 s` · *chuẩn hóa `-18.0 LUFS` khi mix `vidkit`*) -> `voice/locked-2026-12-27/CHA_HUYEN/T031_CHA_HUYEN_5d33ed23a516.wav`
```text
[stern] Huyền… Đứng lại.
```

**`T031.01`** (`HUYỀN` · nghỉ 0,40 s · `[hesitant]` · mới `ep01-full` · `1.920 s` · `-18.0 LUFS` · `TP -2.3`) -> `voice/ep01-full-rework-2027-01-02/T031.01_HUYEN.wav`
```text
[hesitant] Thưa thầy, gọi con ạ?
```

**`T031.02`** (`CHA HUYỀN` · nghỉ 0,45 s · `[icy]` · tái dùng `locked-12-27` · `1.280 s` · *chuẩn hóa `-18.0 LUFS` khi mix `vidkit`*) -> `voice/locked-2026-12-27/CHA_HUYEN/T031.02_CHA_HUYEN_7919f9a51fe4.wav`
```text
[icy] Mày mặc cái gì thế kia?
```

**`T031.02.901`** (`NGƯỜI DẪN` · nghỉ 0,65 s · ghi chú `05`: *Tả cảnh* · tái dùng `locked-12-27` · `5.280 s` · *chuẩn hóa `-18.0 LUFS` khi mix `vidkit`*) -> `voice/locked-2026-12-27/NGUOI_DAN/T031.02.901_NGUOI_DAN_26e0e294b752.wav`
```text
Huyền cúi nhìn xuống mình. Lúc ấy cô mới hiểu cha đang nói đến cái quần trắng.
```

**`T033`** (`CHA HUYỀN` · nghỉ 0,50 s · `[stern]` · tái dùng `locked-12-27` · `3.360 s` · *chuẩn hóa `-18.0 LUFS` khi mix `vidkit`*) -> `voice/locked-2026-12-27/CHA_HUYEN/T033_CHA_HUYEN_4e1fcfd7c0f5.wav`
```text
[stern] Đồ đĩ! Tao đã cho phép mày ăn mặc như thế đấy à?
```

**`T034`** (`MẸ HUYỀN` · nghỉ 0,50 s · `[flustered]` · tái dùng `locked-12-27` · `3.920 s` · *chuẩn hóa `-18.0 LUFS` khi mix `vidkit`*) -> `voice/locked-2026-12-27/ME_HUYEN/T034_ME_HUYEN_54e763899420.wav`
```text
[flustered] Con nhà làm ăn mà quần với áo như thế ai người ta dám rước đi nữa?
```

**`T034.01`** (`NGƯỜI DẪN` · nghỉ 0,65 s · tái dùng `locked-12-27` · `10.480 s` · *chuẩn hóa `-18.0 LUFS` khi mix `vidkit`*) -> `voice/locked-2026-12-27/NGUOI_DAN/T034.01_NGUOI_DAN_7ac667e9fc4b.wav`
```text
Huyền chưa dám cãi một lời. Cô chỉ đứng yên, tay siết chặt quai cặp. Cha cô im lặng — cái im lặng của người đàn ông quen dùng khinh bỉ thay cho lý lẽ.
```

**`T034.05`** (`NGƯỜI DẪN` · nghỉ 0,55 s · `[sarcastic]` · ghi chú `05`: *Mỉa mai* · tái dùng `locked-12-27` · `4.640 s` · *chuẩn hóa `-18.0 LUFS` khi mix `vidkit`*) -> `voice/locked-2026-12-27/NGUOI_DAN/T034.05_NGUOI_DAN_80fe15392d4f.wav`
```text
[sarcastic] Nhưng khổ nỗi, thời ấy người ta lại thích gắn đạo đức vào màu quần.
```

**`T034.06`** (`NGƯỜI DẪN` · nghỉ 0,55 s · `[measured]` · tái dùng `locked-12-27` · `13.120 s` · *chuẩn hóa `-18.0 LUFS` khi mix `vidkit`*) -> `voice/locked-2026-12-27/NGUOI_DAN/T034.06_NGUOI_DAN_59bdfb28d1ea.wav`
```text
[measured] Quần thâm, răng đen thì được xem là nền nếp, đoan trang. Còn quần trắng, răng trắng, giày cao gót, phấn son lại gắn với hình ảnh những cô gái tân thời, những người bắt đầu sống khác với khuôn phép cũ.
```

**`T034.07`** (`NGƯỜI DẪN` · nghỉ 0,55 s · `[dryly]` · tái dùng `locked-12-27` · `8.640 s` · *chuẩn hóa `-18.0 LUFS` khi mix `vidkit`*) -> `voice/locked-2026-12-27/NGUOI_DAN/T034.07_NGUOI_DAN_07696567be52.wav`
```text
[dryly] Mà trong mắt một số người, cứ tân thời là đua đòi. Đua đòi là hư hỏng. Hư hỏng thì… thôi, khỏi cần điều tra thêm.
```

**`T034.07.901`** (`NGƯỜI DẪN` · nghỉ 0,65 s · ghi chú `05`: *Tả cảnh* · tái dùng `locked-12-27` · `2.640 s` · *chuẩn hóa `-18.0 LUFS` khi mix `vidkit`*) -> `voice/locked-2026-12-27/NGUOI_DAN/T034.07.901_NGUOI_DAN_4fa1408fe91c.wav`
```text
Sau cổng, hàng xóm xì xào với nhau.
```

**`T034.08`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[flatly]` · tái dùng `locked-12-27` · `4.480 s` · *chuẩn hóa `-18.0 LUFS` khi mix `vidkit`*) -> `voice/locked-2026-12-27/NGUOI_DAN/T034.08_NGUOI_DAN_1f97c4ab693a.wav`
```text
[flatly] Thế là từ một cái quần trắng đến chữ “đĩ”, người ta chỉ cần đúng một câu mắng.
```

**`T035`** (`NGƯỜI DẪN` · nghỉ 0,65 s · tái dùng `locked-12-27` · `8.320 s` · *chuẩn hóa `-18.0 LUFS` khi mix `vidkit`*) -> `voice/locked-2026-12-27/NGUOI_DAN/T035_NGUOI_DAN_8acaabe66418.wav`
```text
Từ hôm ấy, Huyền vẫn mặc quần trắng. Cha mẹ vẫn lườm nguýt, nhưng nói mãi hóa nhàm, dần dần cũng không ai bắt bẻ nữa.
```

**`T035.01`** (`NGƯỜI DẪN` · nghỉ 0,65 s · tái dùng `locked-12-27` · `9.280 s` · *chuẩn hóa `-18.0 LUFS` khi mix `vidkit`*) -> `voice/locked-2026-12-27/NGUOI_DAN/T035.01_NGUOI_DAN_9b2d34103234.wav`
```text
Cô thắng được chiếc quần trắng… nhưng lại mất dần lòng tin yêu của họ hàng, bạn thân, những người nhất nhất coi quần trắng là dấu hiệu hư thân mất nết.
```

**`T035.02`** (`NGƯỜI DẪN` · nghỉ 1,20 s · `[sober] → [thoughtful]` · tái dùng `locked-12-27` · `15.680 s` · *chuẩn hóa `-18.0 LUFS` khi mix `vidkit`*) -> `voice/locked-2026-12-27/NGUOI_DAN/T035.02_NGUOI_DAN_ebe8f9edfaf6.wav`
```text
[sober] Giá họ đừng nghiệt ngã quá, biết vừa phải, đừng dồn con bé vào góc, có lẽ Huyền đã không đến nỗi nào. [thoughtful] Nhưng vì họ quá đáng, cô yên trí họ là hủ bại mất rồi. Từ đó, cả những lời khuyên đáng nghe nhất cũng không còn giá trị với cô nữa.
```

**`T035.02.1`** (`NGƯỜI DẪN` · nghỉ 1,00 s · `[thoughtful] → [measured]` · mới `ep01-full` · `21.200 s` · `-18.1 LUFS` · `TP -1.8`) -> `voice/ep01-full-rework-2027-01-02/T035.02.1_NGUOI_DAN.wav`
```text
[thoughtful] Trong nhật ký, Huyền tự viết: Em đã nói, sự hư hỏng của em bắt đầu bằng cái quần trắng, đó không là điều vu khoát. Vì rằng nó thay đổi hẳn quan niệm về y phục và cử chỉ của em, và mở đầu cho cái tự do, sự xã giao, sự ham mê hình sắc — [measured] nói tóm lại thì đủ cái thói xấu ngụ trong hai chữ tân thời.
```

**`T035.03`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[measured]` · ghi chú `05`: *Áo trắng giày đầu* · tái dùng `locked-12-27` · `8.240 s` · *chuẩn hóa `-18.0 LUFS` khi mix `vidkit`*) -> `voice/locked-2026-12-27/NGUOI_DAN/T035.03_NGUOI_DAN_46427a33caea.wav`
```text
[measured] Năm ấy Huyền có chiếc áo trắng cô thích nhất, và đôi giày cao gót đầu tiên trong đời. Cô giữ cả hai như giữ một phần tuổi trẻ.
```

### `SC-03.01` — Nhà nứt · `T035.902–T042` (`15` câu · đồng bộ `2027-01-02`)
**Cổng ngữ cảnh 5 lớp (`voice-director`):**
- *1. Không gian & mic:* Phố Hàng Gai nhộn nhịp sau mưa (nhịp nhanh `brisk`) → sân/ngưỡng cửa nhà ông phán 3 giờ sáng & sáng mẹ rời đi (hạ giọng thấp, cận).
- *2. Thể loại / Safe zone:* Trào phúng hai bộ luật đạo đức (`T036–T040`, riêng `T039` thu lại bỏ *oanh liệt*) → dứt hẳn đùa từ `T041` khi mẹ dắt em về quê.
- *3. Tâm lý, muốn/giấu & arc:* Huyền chuyển dần sang tân thời (`~19–20t`), mất lòng tôn kính cha; người cha phơi bày sự giả đạo đức.
- *4. POV / trích lời trực tiếp:* Người kể dẫn montage nén thời gian rồi hạ giọng mở cliffhanger Tập 1 (`T042`: *lá thư không ngày, không tên, không chữ ký*).
- *5. Bàn giao `06`/`06b` & nguồn WAV:* `1` file mới `ep01-full-rework-2027-01-02/` (`T039`, `-18.0 LUFS`) + `14` tái dùng `locked-2026-12-27/` *(chuẩn hóa toàn bộ `-18.0 LUFS` khi mix `vidkit`)*; `BGM-37` chỉ `T036–T037`, tắt hẳn từ `T041`; `SFX-126` điểm 3h, `SFX-150` quạt bà Hai.
- **Diễn xuất:** Hài khô đúng `T036–T040`, dứt hẳn đùa ở `T041`, hạ giọng thấp `T042` nối mượt sang `SCR-04` (`EP01_FULL_HOOK_NEXT`).
- **Âm thanh / nhịp cảnh:** Phố Hà Nội chuyển mùa, xe kéo, đồng hồ điểm 3h, mẹ dắt con qua cổng, rồi giữ yên sau `T042` chuyển vào `SCR-04`.

**`T035.902`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[measured]` · ghi chú `05`: *Chuyển cảnh văn học* · tái dùng `locked-12-27` · `9.040 s` · *chuẩn hóa `-18.0 LUFS` khi mix `vidkit`*) -> `voice/locked-2026-12-27/NGUOI_DAN/T035.902_NGUOI_DAN_9ed4243bb62e.wav`
```text
[measured] Mùa nắng qua. Mùa mưa tới. Chiếc quần trắng đi qua cổng nhà hết lần này đến lần khác… cho đến khi không ai còn ngoái nhìn nó nữa.
```

**`T036`** (`NGƯỜI DẪN` · nghỉ 0,55 s · `[brisk slight]` · ghi chú `05`: *Hài nhẹ* · tái dùng `locked-12-27` · `11.120 s` · *chuẩn hóa `-18.0 LUFS` khi mix `vidkit`*) -> `voice/locked-2026-12-27/NGUOI_DAN/T036_NGUOI_DAN_92856d519d01.wav`
```text
[brisk slight] Chinh phục được cái quần trắng, Huyền kết bạn với mấy cô nhà giàu đặc tân thời. Nay chụp ảnh, mai rửa phim, sáng hiệu thợ may, trưa đàn ca, chiều chợ phiên, tối đáp lễ bạn mới.
```

**`T036.01`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[dryly]` · tái dùng `locked-12-27` · `5.840 s` · *chuẩn hóa `-18.0 LUFS` khi mix `vidkit`*) -> `voice/locked-2026-12-27/NGUOI_DAN/T036.01_NGUOI_DAN_a873c2bc605b.wav`
```text
[dryly] Không bao lâu, em đã hết nữ hạnh, nữ công để trở nên một gái tân thời ghê gớm.
```

**`T037.901`** (`NGƯỜI DẪN` · nghỉ 0,65 s · ghi chú `05`: *Tả cảnh* · tái dùng `locked-12-27` · `3.440 s` · *chuẩn hóa `-18.0 LUFS` khi mix `vidkit`*) -> `voice/locked-2026-12-27/NGUOI_DAN/T037.901_NGUOI_DAN_52e0771056c8.wav`
```text
Huyền khựng lại nửa nhịp… rồi cô ngẩng đầu lên.
```

**`T037`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[sober]` · tái dùng `locked-12-27` · `21.120 s` · *chuẩn hóa `-18.0 LUFS` khi mix `vidkit`*) -> `voice/locked-2026-12-27/NGUOI_DAN/T037_NGUOI_DAN_c39346adfa26.wav`
```text
[sober] Trước những lời công kích của phái cổ, Huyền lại càng hóa ra kiêu ngạo, càng thêm tự tín. Bởi những tiếng lãng mạn, hư hỏng mà người ta buộc cho cô, thực chẳng có nghĩa lý gì. Cô chưa phải lòng một ai, vẫn còn trinh trắng. Những lời khuyên răn chỉ khiến cô thêm ác cảm. Ít lâu sau, người ta cũng đành để mặc Huyền tự do, mặc thích vẫy vùng.
```

**`T038.901`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[low tone]` · ghi chú `05`: *Tả cảnh* · tái dùng `locked-12-27` · `6.960 s` · *chuẩn hóa `-18.0 LUFS` khi mix `vidkit`*) -> `voice/locked-2026-12-27/NGUOI_DAN/T038.901_NGUOI_DAN_a77b60ddb133.wav`
```text
[low tone] Ba giờ đêm, cha say, xe kéo đưa về tới cổng. Trong nhà, mẹ vẫn chờ bên mâm cơm đã nguội.
```

**`T038`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[dryly]` · ghi chú `05`: *Hài khô* · tái dùng `locked-12-27` · `15.360 s` · *chuẩn hóa `-18.0 LUFS` khi mix `vidkit`*) -> `voice/locked-2026-12-27/NGUOI_DAN/T038_NGUOI_DAN_f2411b17905c.wav`
```text
[dryly] Trong khi Huyền ngày một tân thời, cha cô cũng bỗng dưng thay đổi cả tâm tính. Xưa kia đạo đức bao nhiêu, bây giờ đâm ra chơi bời bấy nhiêu. Thường đêm nào cũng đến ba giờ sáng mới về. Không hiểu cờ bạc hay trai gái, có khi là đủ cả com-bô.
```

**`T038.01`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[quietly, weary] → [flatly]` · tái dùng `locked-12-27` · `9.680 s` · *chuẩn hóa `-18.0 LUFS` khi mix `vidkit`*) -> `voice/locked-2026-12-27/NGUOI_DAN/T038.01_NGUOI_DAN_3b7994ad7596.wav`
```text
[quietly, weary] Mẹ Huyền tủi thân khóc lóc, người sút dần, mặt hốc hác. Bề ngoài gia đình vẫn yên vui. [flatly] Bên trong, cái thế trận đã đổ sụp từ lâu.
```

**`T039.901`** (`NGƯỜI DẪN` · nghỉ 0,65 s · ghi chú `05`: *Tả cảnh* · tái dùng `locked-12-27` · `4.880 s` · *chuẩn hóa `-18.0 LUFS` khi mix `vidkit`*) -> `voice/locked-2026-12-27/NGUOI_DAN/T039.901_NGUOI_DAN_62037a8124bb.wav`
```text
Cha đưa người vợ bé bụng lùm lùm vào nhà. Mẹ sững lại ở ngưỡng cửa.
```

**`T039`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[dryly]` · mới `ep01-full` · `18.800 s` · `-18.0 LUFS` · `TP -1.8`) -> `voice/ep01-full-rework-2027-01-02/T039_NGUOI_DAN.wav`
```text
[dryly] Rồi một hôm, cha Huyền thú nhận đã trót ăn nằm với một chị ả đào, nay người ta có mang. Sau vài trận cãi cọ với vợ, ông oanh liệt rước cô vợ bé về nhà. Thật cũng lạ đời. Người từng mắng con gái mặc quần trắng là đồ đĩ, nay lại đường hoàng đưa vợ lẽ về sống chung.
```

**`T040.901`** (`NGƯỜI DẪN` · nghỉ 0,65 s · ghi chú `05`: *Tả cảnh* · tái dùng `locked-12-27` · `8.880 s` · *chuẩn hóa `-18.0 LUFS` khi mix `vidkit`*) -> `voice/locked-2026-12-27/NGUOI_DAN/T040.901_NGUOI_DAN_528f8b463b7a.wav`
```text
Mẹ dắt con nhỏ về quê. Huyền ở lại, đứng giữa sân nhìn theo. Sau cửa sổ, bà hai phe phẩy quạt. Cổng khép lại.
```

**`T040`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[wryly] → [dryly]` · ghi chú `05`: *Hài khô* · tái dùng `locked-12-27` · `19.520 s` · *chuẩn hóa `-18.0 LUFS` khi mix `vidkit`*) -> `voice/locked-2026-12-27/NGUOI_DAN/T040_NGUOI_DAN_e735e859207c.wav`
```text
[wryly] Mẹ Huyền không chịu nổi, dắt mấy đứa con nhỏ về quê. Cha cô thì mải mê với vợ bé. Cái nhà từng nổi trận lôi đình vì một chiếc quần trắng, giờ tan tác vì chính người đứng ra giữ gìn gia phong. [dryly] Nói theo cách bây giờ, tình hình hơi khê. Nhưng người gây ra chuyện thì có vẻ chẳng thấy khê chút nào.
```

**`T041`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[low, steady]` · tái dùng `locked-12-27` · `12.240 s` · *chuẩn hóa `-18.0 LUFS` khi mix `vidkit`*) -> `voice/locked-2026-12-27/NGUOI_DAN/T041_NGUOI_DAN_adb6aa4474b3.wav`
```text
[low, steady] Còn Huyền, lại tân thời hơn một chút nữa. Tuổi xuân đang nảy nở mạnh mẽ, gia đình thì mỗi người một ngả. Cô đã mất lòng tôn kính cha… nhưng chưa biết phải đặt lòng tin vào đâu.
```

**`T042.901`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[measured]` · ghi chú `05`: *Tả cảnh* · tái dùng `locked-12-27` · `7.840 s` · *chuẩn hóa `-18.0 LUFS` khi mix `vidkit`*) -> `voice/locked-2026-12-27/NGUOI_DAN/T042.901_NGUOI_DAN_d412c57624bd.wav`
```text
[measured] Huyền đứng lâu trước tủ kính Hàng Gai. Trong tủ là đôi giày cao gót đen. Bạn cười giục đi… cô vẫn chưa rời mắt.
```

**`T042`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[low tone]` · ghi chú `05`: *Lá thư trong hộp gương lược* · tái dùng `locked-12-27` · `8.640 s` · *chuẩn hóa `-18.0 LUFS` khi mix `vidkit`*) -> `voice/locked-2026-12-27/NGUOI_DAN/T042_NGUOI_DAN_dbf38a3e3aae.wav`
```text
[low tone] Và đúng lúc ấy, trong hộp gương lược của Huyền xuất hiện một lá thư kỳ quái. Không ngày… không tên người nhận… không chữ ký.
```

### Đóng gói Tập 1 (`SCR-04`) & Cầu nối Tập 2 (`EP02-OPEN`) · `SERIES_EP01_FULL.md` (`3` câu · đồng bộ `2027-01-02`)
- **Nguồn:** [`SERIES_EP01_FULL.md`](SERIES_EP01_FULL.md) · `BGM-49` · cả `3` clip đã gen tại `voice/ep01-full-rework-2027-01-02/` (`-18.0 LUFS`, `STT 1.0`).

**`EP01_FULL_HOOK_NEXT`** (`NGƯỜI DẪN` · nghỉ 1,00 s · `[measured] → [sober]` · *SCR-04 · 1.00–8.50 s+ · nối sang Tập 2* · mới `ep01-full` · `10.960 s` · `-18.0 LUFS` · `TP -1.8`) -> `voice/ep01-full-rework-2027-01-02/EP01_FULL_HOOK_NEXT_NGUOI_DAN.wav`
```text
[measured] Lá thư không ngày, không tên, không chữ ký. Kẻ lén đặt nó vào hộp gương lược của Huyền… [sober] lại chính là người vẫn âm thầm bước qua cổng nhà từ những tháng trước.
```

**`EP01_FULL_CTA`** (`NGƯỜI DẪN` · đuôi `BGM-49` tới `20.0 s` · `[warmly]` · *SCR-04 · sau HOOK_NEXT · CTA cuối Tập 1* · mới `ep01-full` · `7.120 s` · `-18.0 LUFS` · `TP -1.8`) -> `voice/ep01-full-rework-2027-01-02/EP01_FULL_CTA_NGUOI_DAN.wav`
```text
[warmly] Ở lại cùng Văn Vở Nổi Loạn — để xem người anh họ đứng đắn ấy sắp giữ gìn Huyền, hay trở thành vết nứt đầu tiên.
```

**`EP02_BRIDGE`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[measured]` · *EP02-OPEN · sau thẻ tựa `SCR-01` Tập 2 · nối vào `T042.902`* · mới `ep01-full` · `10.000 s` · `-18.0 LUFS` · `TP -1.8`) -> `voice/ep01-full-rework-2027-01-02/EP02_BRIDGE_NGUOI_DAN.wav`
```text
[measured] Sau khi bị cha mắng vì chiếc quần trắng và thấy ông rước vợ bé về nhà, Huyền không còn tin ai nữa — cho tới chiều một người anh họ ôm sách cũ bước vào cổng.
```

### `SC-04` — Người anh họ · `T042.902–T054`
**Cổng ngữ cảnh 5 lớp (`voice-director`):**
- *1. Không gian & mic:* Cổng/hành lang nhà ông phán và bàn gương trưa vắng (kín, gần mic khi mở thư `T051–T052.01`).
- *2. Thể loại / Safe zone:* Kể chuyện tinh tế xen châm biếm nhẹ thói *lạm quyền trong tình họ mạc* (`T045–T050.01`, `T054`); giữ thiện cảm với sự nghèo của Lưu.
- *3. Tâm lý, muốn/giấu & arc:* Lưu hiền lành, tự ti, giấu lòng ghen dưới vỏ đạo đức; Huyền dửng dưng ban đầu rồi sắc sảo phản đòn (`T048`).
- *4. POV / trích lời trực tiếp:* Người kể đọc lại ý lá thư ẩn danh và đặt nghi vấn như hồ sơ điều tra nhẹ.
- *5. Bàn giao `06`/`06b` & `stability`:* `BGM-36` mảnh ở `KF01–02`, rút trước `T051`; `SFX-151` máy chữ, `SFX-104` phong bì; target `stability=0.49` (`T047=0.54`, `T048=0.46`).
- **Diễn xuất:** Kể chậm rãi, ấm ở phần giới thiệu Lưu, mỉa rất mỏng ở `T050.01` và `T054`. *(Cấm lặp: Không biến Lưu thành nhân vật phản diện lộ liễu; giữ sự nghèo và vụng về thật.)*
- **Âm thanh / nhịp cảnh:** Then cổng mở, sách cũ chạm nhau, tiếng quạt/đèn bàn, hộp gương lược.

**`T042.902`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[quietly]` · ghi chú gốc: *Chuyển cảnh văn học*) -> `voice/locked-2026-12-27/NGUOI_DAN/T042.902_NGUOI_DAN_416c8a8fcc8e.wav`
```text
Một buổi chiều, then cổng khẽ mở. Tiếng sách cũ chạm nhau ngoài sân. Người anh họ bước vào nhà, lặng như một cái bóng.
```

**`T043`** (`NGƯỜI DẪN` · nghỉ 0,55 s · `[measured]` · ghi chú gốc: *Hook, trầm*) -> `voice/locked-2026-12-27/NGUOI_DAN/T043_NGUOI_DAN_9317dede8687.wav`
```text
[measured] Nguyễn Lưu đến nhà Huyền để học. Nhưng chẳng bao lâu, chuyện sách đèn lại không còn là điều duy nhất khiến anh bận tâm.
```

**`T043.01`** (`NGƯỜI DẪN` · nghỉ 0,55 s · ghi chú gốc: *Kể, chậm*) -> `voice/locked-2026-12-27/NGUOI_DAN/T043.01_NGUOI_DAN_5f177453fa34.wav`
```text
Lá thư trong hộp gương lược ấy, cũng từ những tháng ngày lặng lẽ ấy mà ra.
```

**`T043.02`** (`NGƯỜI DẪN` · nghỉ 0,55 s · `[measured]` · ghi chú gốc: *Tả cảnh*) -> `voice/locked-2026-12-27/NGUOI_DAN/T043.02_NGUOI_DAN_5cefc8f39fea.wav`
```text
[measured] Buổi chiều đầu tiên anh đến, Nguyễn Lưu ôm mấy cuốn sách cũ bước qua cổng. Anh khoảng hai mươi bốn tuổi, áo dài the đen đã sờn, quần trắng, dáng gầy và lặng.
```

**`T043.03`** (`NGƯỜI DẪN` · nghỉ 0,55 s · ghi chú gốc: *Giải thích đời*) -> `voice/locked-2026-12-27/NGUOI_DAN/T043.03_NGUOI_DAN_b4528d2c424d.wav`
```text
Lưu là anh họ của Huyền, con một bà bác ngoại. Cha mẹ buôn bán ở Lào Cai, anh về Hà Nội học lên bậc trung đẳng, đến ở tại nhà Huyền để cùng anh ruột cô học tập cho có bạn sách đèn.
```

**`T043.04`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[dryly]` · ghi chú gốc: *Deadpan*) -> `voice/locked-2026-12-27/NGUOI_DAN/T043.04_NGUOI_DAN_d8575948eeed.wav`
```text
[dryly] Anh ruột Huyền ra đón, hai người vào phòng học. Huyền áo màu son phấn đi ngang qua hành lang, chỉ liếc một cái rồi đi tiếp.
```

**`T044`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[dryly]` · ghi chú gốc: *Deadpan*) -> `voice/locked-2026-12-27/NGUOI_DAN/T044_NGUOI_DAN_46ad4d648593.wav`
```text
[dryly] Huyền chẳng đặc biệt chú ý. Nhà cô lúc ấy người ra người vào đã đủ loạn, thêm một ông anh họ ôm sách cũ thì có gì đáng nhìn.
```

**`T045.901`** (`NGƯỜI DẪN` · nghỉ 0,65 s · ghi chú gốc: *CH-9 tả cảnh*) -> `voice/locked-2026-12-27/NGUOI_DAN/T045.901_NGUOI_DAN_1ee4a7e1e3d9.wav`
```text
Huyền nhếch môi nhìn Lưu cắm cúi học.
```

**`T045`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[conversational] → [steady]` · ghi chú gốc: *Kể*) -> `voice/locked-2026-12-27/NGUOI_DAN/T045_NGUOI_DAN_c3e9bbd839c1.wav`
```text
[conversational] Lưu có nhiều nết tốt và rất ít tính xấu. Khác hẳn bạn hữu của anh Huyền, những người lười biếng, ham chơi, đua ăn đua mặc, coi chim gái là thủ đoạn anh hùng, [steady] Lưu siêng năng, chăm chỉ, đứng đắn đến lạ.
```

**`T046`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[wryly]` · ghi chú gốc: *Hài nhẹ*) -> `voice/locked-2026-12-27/NGUOI_DAN/T046_NGUOI_DAN_c27b62e0d210.wav`
```text
[wryly] Giữa một nhà mà người lớn bận chơi bời, thanh niên bận tán gái, Lưu lại chỉ bận học. Một người đứng đắn đến mức, ở thời buổi ấy, xem ra cũng hơi lạc lõng.
```

**`T046.01`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[thoughtful] → [dryly]` · ghi chú gốc: *Trầm, gợi*) -> `voice/locked-2026-12-27/NGUOI_DAN/T046.01_NGUOI_DAN_b3fa7c4389d9.wav`
```text
[thoughtful] Huyền có yêu Lưu không? Chưa. Ban đầu chỉ là kính trọng, một chút thiện cảm. Nhưng vì là anh em họ, hai người lại được tự do trò chuyện, chẳng ai nghi ngờ. Người ngoài cứ tưởng đã có họ thì không thể phải lòng nhau. [dryly] Còn ái tình, xem ra chẳng mấy khi chịu nghe theo gia phả.
```

**`T047`** (`LƯU` · nghỉ 0,45 s · `[guarded]` · ghi chú gốc: *Khó chịu, cố giữ lễ*) -> `voice/locked-2026-12-27/LUU/T047_LUU_2ec5a60e982a.wav`
```text
[guarded] Cô đi chơi khuya thế này… người ta lại nói ra nói vào.
```

**`T048`** (`HUYỀN` · nghỉ 0,45 s · `[clipped]` · ghi chú gốc: *Kiêu, đáp trả*) -> `voice/locked-2026-12-27/HUYEN/T048_HUYEN_6c2285a25a0a.wav`
```text
[clipped] Người ta nói quen rồi anh. Anh ở nhà em, hay anh định làm cha thứ hai của em ?
```

**`T048.901`** (`NGƯỜI DẪN` · nghỉ 0,65 s · ghi chú gốc: *CH-9 tả cảnh*) -> `voice/locked-2026-12-27/NGUOI_DAN/T048.901_NGUOI_DAN_17252a2e01e4.wav`
```text
Lưu sững lại, cúi xuống ôm sách. Anh rút vào phòng, khép cửa.
```

**`T049`** (`NGƯỜI DẪN` · nghỉ 0,65 s · ghi chú gốc: *Trầm*) -> `voice/locked-2026-12-27/NGUOI_DAN/T049_NGUOI_DAN_7deb9c0ce850.wav`
```text
Lưu hết sức phản đối những cử chỉ tân thời của Huyền. Khi thì khuyên răn ngọt ngào, khi nói xa xôi bóng gió, khi lại mỉa mai dọa nạt. Anh dần can thiệp vào đời nữ sinh lãng mạn của cô, tìm cách ly gián cô với mấy cô bạn mới mà anh cho là đồ hư.
```

**`T050`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[sober]` · ghi chú gốc: *Sắc lạnh*) -> `voice/locked-2026-12-27/NGUOI_DAN/T050_NGUOI_DAN_55f370efb1ca.wav`
```text
[sober] Nhất là sau những lúc Huyền đi chơi xa, hay chuyện phiếm thân mật với bạn thiếu niên, mặt Lưu lại sa sầm. Cử chỉ của anh tố cáo rõ ràng: anh ghen, và đã lạm quyền trong tình họ mạc.
```

**`T050.01`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[conversational] → [dryly]` · ghi chú gốc: *Giải thích đời thường, mỉa mai nhẹ*) -> `voice/locked-2026-12-27/NGUOI_DAN/T050.01_NGUOI_DAN_0d79d08b2b30.wav`
```text
[chuckles conversational ] “Lạm quyền trong tình họ mạc”, nghe hơi cổ nhỉ? Nói dễ hiểu, Lưu là anh họ, nên có thể lấy danh nghĩa người nhà mà khuyên bảo Huyền. Nhưng khuyên một hồi, anh bắt đầu quản luôn chuyện cô đi đâu, chơi với ai. [dryly] Mà khổ nỗi, cái khiến anh khó chịu lại chẳng hẳn là tình anh em. Anh ghen. Chỉ là chưa có tư cách người yêu, nên đành mượn tạm tư cách anh họ.
```

**`T051`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[curious]` · ghi chú gốc: *Chậm, gợi*) -> `voice/locked-2026-12-27/NGUOI_DAN/T051_NGUOI_DAN_1ce7729af299.wav`
```text
[curious] Một hôm, Huyền tình cờ thấy trong hộp gương lược của mình một phong bì. Bóc ra xem, đó là một lá thư kỳ quái, đánh máy chữ, không đề ngày, không tên người nhận, cũng không chữ ký.
```

**`T052`** (`NGƯỜI DẪN` · nghỉ 0,65 s · ghi chú gốc: *Trầm, chậm*) -> `voice/locked-2026-12-27/NGUOI_DAN/T052_NGUOI_DAN_f0e28f389856.wav`
```text
Lá thư không đề tên người gửi, cũng chẳng ghi người nhận. Chỉ toàn những lời bàn về ái tình, nghiêm trang như một bài luân lý, mà lại được giấu trong hộp gương lược của một cô gái.
```

**`T052.01`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[thoughtful]` · ghi chú gốc: *Sắc lạnh, gợi tò mò*) -> `voice/locked-2026-12-27/NGUOI_DAN/T052.01_NGUOI_DAN_43d87e8a8617.wav`
```text
[thoughtful] Người viết khuyên đừng thề nguyền, bởi lòng người dễ đổi thay khi dục vọng nổi lên. Lời lẽ nghe như đang dạy đời. Nhưng điều lạ nhất là: người viết dường như biết rất rõ mình muốn cảnh cáo ai.
```

**`T052.01.901`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[low tone]` · ghi chú gốc: *CH-9 tả cảnh*) -> `voice/locked-2026-12-27/NGUOI_DAN/T052.01.901_NGUOI_DAN_7ca22c95ce6f.wav`
```text
Sau cánh cửa, bóng Lưu ôm sách dừng lại. Anh nhíu mày, lắng nghe phản ứng của Huyền.
```

**`T053`** (`HUYỀN` · nghỉ 0,65 s · `[wryly]` · ghi chú gốc: *Nhỏ, tự ái*) -> `voice/locked-2026-12-27/HUYEN/T053_HUYEN_ff54a2b31504.wav`
```text
[wryly] Ai để cái này vào hộp lược của mình vậy… Chưa gì đã yên trí mình là đứa hư hỏng rồi sao?
```

**`T054`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[steady]` · ghi chú gốc: *Hook cuối cảnh*) -> `voice/locked-2026-12-27/NGUOI_DAN/T054_NGUOI_DAN_5b318dce83b5.wav`
```text
[steady] Huyền xét mãi. [chuckles] Trong nhà này, người đủ chăm chỉ để dịch cả một bài luân lý về ái tình, rồi lén nhét vào hộp lược của cô, xem ra chỉ có một ứng viên. Thủ phạm chưa thú nhận, nhưng hồ sơ đã khá rõ. Huyền quyết định hỏi phăng ngay cho ra manh mối.
```

### `SC-05` — Lá thư trong hộp lược · `T054.902–T084`
**Cổng ngữ cảnh 5 lớp (`voice-director`):**
- *1. Không gian & mic:* Phòng học buổi trưa oi vắng nhà (rất gần mic, `hushed`/`quietly` sợ đánh thức nhà) → đoạn bình luận thẳng trực diện với khán giả (`T083.01–T083.13`).
- *2. Thể loại / Safe zone:* Đối chất nghiêm tuyệt đối ở `T075–T083` (0 hài, 0 `[sad]` bề mặt!); chỉ mở hài khô Bách khoa sau `T083.01`.
- *3. Tâm lý, muốn/giấu & arc:* Huyền ban đầu kiêu (`T070`, `T074`) rồi vỡ trận hoảng sợ (`T078`); Lưu xấu hổ, nghẹn run vì mối tình bị cấm đoán (`T079–T082`).
- *4. POV / trích lời trực tiếp:* Người kể đứng lặng suốt màn thú nhận, rồi phá tường thứ tư bình luận diễn biến tâm lý ở `T083.01–T083.13`.
- *5. Bàn giao `06`/`06b` & `stability`:* Sạch nhạc hoàn toàn suốt `T075–T083` (chỉ ve `SFX-135` + đồng hồ `SFX-32`); `BGM-45` mảnh sau `T083`; target `stability=0.46` (peak Lưu `T079/T079.05=0.37–0.38`, hài `T083.10=0.42`).
- **Diễn xuất:** Căng dần buổi trưa vắng, chân thành ở Lưu, chuyển mượt sang bình luận tỉnh bơ cuối cảnh. *(Cấm lặp: Không chen hài hay `[dryly]` vào `T075–T083` lúc Lưu thú nhận.)*
- **Âm thanh / nhịp cảnh:** Ve trưa, đồng hồ quả lắc xa, lá thư sột soạt, im lặng căng giữa hai ghế.

**`T054.902`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[low tone]` · ghi chú gốc: *Chuyển cảnh văn học*) -> `voice/locked-2026-12-27/NGUOI_DAN/T054.902_NGUOI_DAN_ab5bbc84ec54.wav`
```text
[low tone] Trưa hôm sau, nhà vắng. Ve kêu ngoài sân. Đồng hồ quả lắc xa xa. Huyền cầm lá thư đi qua hành lang, nhẹ như sợ đánh thức cả căn nhà.
```

**`T069`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[quietly]` · ghi chú gốc: *Kể, chậm*) -> `voice/locked-2026-12-27/NGUOI_DAN/T069_NGUOI_DAN_f28b029a6221.wav`
```text
[quietly] Buổi trưa hôm ấy, thừa lúc nhà vắng, Lưu đang ôm trán trước quyển toán pháp. Huyền rón rén đến bên, đặt lá thư giữa bàn. Lưu trông thấy mẩu giấy là ngẩn mặt ra. Cử chỉ ấy đã đủ tố cáo anh.
```

**`T070`** (`HUYỀN` · nghỉ 0,45 s · `[guarded]` · ghi chú gốc: *Dịu dàng, tra hỏi*) -> `voice/locked-2026-12-27/HUYEN/T070_HUYEN_eeeca2d9fe09.wav`
```text
[guarded] Anh để thư này vào hộp lược của em làm gì?
```

**`T071`** (`LƯU` · nghỉ 0,55 s · `[flustered]` · ghi chú gốc: *Ấp úng, vụng*) -> `voice/locked-2026-12-27/LUU/T071_LUU_8cfd1b0b026e.wav`
```text
[flustered] Những câu ấy tôi dịch ở một cuốn sách Tây… tưởng cô xem thì cũng có… cũng có phần bổ ích cho cô.
```

**`T072`** (`HUYỀN` · nghỉ 0,45 s · `[wryly]` · ghi chú gốc: *Mai mỉa, tự ái*) -> `voice/locked-2026-12-27/HUYEN/T072_HUYEN_6a937e7bfebb.wav`
```text
[wryly] Anh đã yên trí tôi là người hư hỏng mất rồi, phải không?
```

**`T073`** (`LƯU` · nghỉ 0,55 s · `[hesitant]` · ghi chú gốc: *Nhỏ, sợ*) -> `voice/locked-2026-12-27/LUU/T073_LUU_b0b713db7a1b.wav`
```text
[hesitant] Tôi… tôi chưa yên trí, nhưng mà tôi sợ thế lắm.
```

**`T074`** (`HUYỀN` · nghỉ 0,65 s · `[clipped]` · ghi chú gốc: *Giận, dồn*) -> `voice/locked-2026-12-27/HUYEN/T074_HUYEN_a4806dcc6438.wav`
```text
[clipped] Thế là anh khinh tôi! Anh có quyền gì… phải, anh có quyền gì?
```

**`T075.901`** (`NGƯỜI DẪN` · nghỉ 0,65 s · ghi chú gốc: *CH-9 tả cảnh*) -> `voice/locked-2026-12-27/NGUOI_DAN/T075.901_NGUOI_DAN_3c816c58c1fc.wav`
```text
Lưu mắt đỏ, giọng nghẹn lại. Huyền khựng lại, nụ cười mai mỉa tắt dần.
```

**`T075`** (`LƯU` · nghỉ 0,75 s · `[quietly, trembling]` · ghi chú gốc: *Nghẹn, quả quyết*) -> `voice/locked-2026-12-27/LUU/T075_LUU_a779f03c6525.wav`
```text
[quietly, firmly] Phải, [quietly, trembling] tôi có quyền gì đâu, tôi không có quyền gì cả! [quietly, trembling] Cô chỉ là em họ tôi mà thôi. Nhưng mà… nếu cô hư, thì tôi đây… sẽ là người đau khổ nhất.
```

**`T076`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[thoughtful]` · ghi chú gốc: *Trầm, sắc*) -> `voice/locked-2026-12-27/NGUOI_DAN/T076_NGUOI_DAN_4b7330900703.wav`
```text
[thoughtful] Thật là chí nguy. Huyền hối thì đã muộn. Nếu không có cuộc tra khảo này, Lưu không bao giờ dám ngỏ lòng yêu với cô. Một người cầm sách như anh, nói ra miệng là yêu em họ mình, chẳng khác nào tự thú một điều xấu xa bẩn thỉu.
```

**`T077`** (`LƯU` · nghỉ 0,55 s · `[hesitant]` · ghi chú gốc: *Hậm hực, kể lể*) -> `voice/locked-2026-12-27/LUU/T077_LUU_e38cd29bbf7f.wav`
```text
[hesitant] Thật thế… bây giờ thì đã đến lúc tôi nói toang cái mối khổ tâm của tôi ra! Cô… cô không biết rằng…
```

**`T077.01`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[quietly]` · ghi chú gốc: *Trầm, tâm lý*) -> `voice/locked-2026-12-27/NGUOI_DAN/T077.01_NGUOI_DAN_f4996a5fe7ba.wav`
```text
[quietly] Có lẽ Huyền đã đoán được Lưu muốn nói gì rồi. Chỉ là đoán trong đầu một chuyện, nghe người ta nói thẳng ra lại là chuyện khác. Một nửa trong cô muốn nghe cho hết, một nửa chỉ muốn bịt tai chạy đi. Cô muốn van anh đừng nói nữa, mà cổ cứ nghẹn lại. Sợ anh nói tiếp, lại cũng sợ anh im luôn. Vì một khi đã nghe rồi, cô không thể giả vờ như chưa biết nữa.
```

**`T078`** (`HUYỀN` · nghỉ 0,45 s · `[low tone]` · ghi chú gốc: *Van, nghẹn*) -> `voice/locked-2026-12-27/HUYEN/T078_HUYEN_3fe14d9a8a8d.wav`
```text
[low tone] Thôi anh im đi! Anh im đi… tôi van anh.
```

**`T079`** (`LƯU` · nghỉ 0,45 s · `[quietly, trembling]` · ghi chú gốc: *Khóc, nghẹn*) -> `voice/locked-2026-12-27/LUU/T079_LUU_e3d0af01d009.wav`
```text
[quietly, trembling] Thật đấy, tôi đã… tôi đã đau khổ lắm!
```

**`T079.01`** (`LƯU` · nghỉ 0,45 s · `[gentle, close]` · ghi chú gốc: *Trào ra*) -> `voice/locked-2026-12-27/LUU/T079.01_LUU_38054453387a.wav`
```text
[gentle, close] Huyền ơi, cô… em không biết rằng anh là người khổ sở nhất đời vì yêu em…
```

**`T079.02`** (`LƯU` · nghỉ 0,45 s · `[quietly]` · ghi chú gốc: *Đứt quãng*) -> `voice/locked-2026-12-27/LUU/T079.02_LUU_d74af0635352.wav`
```text
[quietly] Một mối tình u ẩn… thất vọng… Đã bao lâu nay rồi…
```

**`T079.03`** (`LƯU` · nghỉ 0,45 s · `[quietly, bitter]` · ghi chú gốc: *Kể lể*) -> `voice/locked-2026-12-27/LUU/T079.03_LUU_f40795378f9b.wav`
```text
[quietly, bitter] Anh định sống đau khổ… để yêu em một cách tối tăm…
```

**`T079.04`** (`LƯU` · nghỉ 0,55 s · `[quietly, trembling]` · ghi chú gốc: *Oán, vỡ*) -> `voice/locked-2026-12-27/LUU/T079.04_LUU_63a607738444.wav`
```text
[quietly, trembling] Ấy thế mà em cứ lãng mạn, cứ tân thời! Anh không thể nín được nữa!
```

**`T079.05`** (`LƯU` · nghỉ 0,85 s · `[quietly, bitter] → [softly]` · ghi chú gốc: *Khóc, oán Tạo hóa*) -> `voice/locked-2026-12-27/LUU/T079.05_LUU_88324ef3adfa.wav`
```text
[quietly, bitter] Anh đương oán trách Tạo hóa sao lại sinh ra là anh có họ với em, làm cho anh không được yêu em… không thể lấy được em, phải khổ sở… [softly] Huyền…! Huyền ơi, Huyền!
```

**`T080`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[measured]` · ghi chú gốc: *Trầm*) -> `voice/locked-2026-12-27/NGUOI_DAN/T080_NGUOI_DAN_a4d2adfb0305.wav`
```text
[measured] Trống ngực Huyền đập rộn ràng, chân tay run lên như bị gió lạnh. Cô sắp nức nở thì Lưu khóc xì xụt, và nước mắt của anh gợi nước mắt của cô chảy ra lã chã. Cô thấy chóng mặt như sắp té nhào từ lầu cao xuống mặt đất.
```

**`T081`** (`NGƯỜI DẪN` · nghỉ 0,55 s · ghi chú gốc: *Sắc lạnh, đời*) -> `voice/locked-2026-12-27/NGUOI_DAN/T081_NGUOI_DAN_f9d98409df38.wav`
```text
Bọn thiếu niên vẫn chim Huyền bằng cười cợt, liếc mắt, bông đùa, thư văn hoa đầy giọng giả dối.
```

**`T081.01`** (`NGƯỜI DẪN` · nghỉ 0,55 s · `[flatly]` · ghi chú gốc: *Deadpan*) -> `voice/locked-2026-12-27/NGUOI_DAN/T081.01_NGUOI_DAN_d32772ed63ed.wav`
```text
[flatly] Chỉ làm cô lộn ruột.
```

**`T081.02`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[thoughtful]` · ghi chú gốc: *Trầm, punchline cụ Phụng*) -> `voice/locked-2026-12-27/NGUOI_DAN/T081.02_NGUOI_DAN_a1e1b99d77cc.wav`
```text
[thoughtful] Còn Lưu chim gái bằng sự thành thực, bằng đau khổ, bằng nước mắt. Gái nào trơ trơ như sắt đá cho được.
```

**`T082`** (`LƯU` · nghỉ 0,75 s · `[quietly, weary]` · ghi chú gốc: *Rắn rỏi bất đắc dĩ*) -> `voice/locked-2026-12-27/LUU/T082_LUU_c5b674c7f523.wav`
```text
[quietly, weary] Thôi, tôi xin lỗi em, xin lỗi cô. Cô tha thứ cho, vâng, xin cô cho những lời vừa nói là không đáng để lọt vào tai. Chúng ta đã là anh em họ với nhau, cô không tha lỗi cho tôi thì cũng xin cô giữ kín câu chuyện xảy ra, kẻo người ngoài… dù là…
```

**`T083`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[softly] → [thoughtful]` · ghi chú gốc: *Chậm, gợi*) -> `voice/locked-2026-12-27/NGUOI_DAN/T083_NGUOI_DAN_a25ebad4b089.wav`
```text
[slightly hushed] Huyền đứng mãi, không dám quay mặt lại, vẫn ra ý đợi chờ xem Lưu có nói thêm gì nữa không. Anh chỉ trầm ngâm. Thì cô ung dung xuống dưới nhà. [thoughtful] Nhưng chính thật ra, cô đã bị một mũi tên của ái tình trúng giữa tim rồi, [chuckles] hết phương cứu chữa.
```

**`T083.01`** (`NGƯỜI DẪN` · nghỉ 0,55 s · ghi chú gốc: *Tỉnh bơ, phá tường thứ tư*) -> `voice/locked-2026-12-27/NGUOI_DAN/T083.01_NGUOI_DAN_2348334e3c8a.wav`
```text
[thoughtful] Khoan đã. Đến đây chắc có bạn đang thắc mắc giống tôi.
```

**`T083.02`** (`NGƯỜI DẪN` · nghỉ 0,55 s · `[curious]` · ghi chú gốc: *Hỏi khán giả*) -> `voice/locked-2026-12-27/NGUOI_DAN/T083.02_NGUOI_DAN_4b578c9db9b5.wav`
```text
[curious] Lưu yêu Huyền từ lúc nào vậy?
```

**`T083.03`** (`NGƯỜI DẪN` · nghỉ 0,55 s · `[dryly]` · ghi chú gốc: *Deadpan*) -> `voice/locked-2026-12-27/NGUOI_DAN/T083.03_NGUOI_DAN_fde1b9a39199.wav`
```text
[dryly] Mới thấy anh ôm sách, rồi khuyên răn, rồi ghen, giờ đã đau khổ nhất đời vì yêu.
```

**`T083.04`** (`NGƯỜI DẪN` · nghỉ 0,55 s · ghi chú gốc: *Trò chuyện trực tiếp*) -> `voice/locked-2026-12-27/NGUOI_DAN/T083.04_NGUOI_DAN_dee05e048f5c.wav`
```text
Diễn biến hơi nhanh, đúng không?
```

**`T083.05`** (`NGƯỜI DẪN` · nghỉ 0,55 s · `[thoughtful]` · ghi chú gốc: *Phân tích đời*) -> `voice/locked-2026-12-27/NGUOI_DAN/T083.05_NGUOI_DAN_ee9ba22a8fb5.wav`
```text
[thoughtful] Cụ Vũ Trọng Phụng kể rất rõ Lưu yêu đến mức nào, nhưng lại không dành nhiều trang cho chuyện anh bắt đầu yêu ra sao.
```

**`T083.06`** (`NGƯỜI DẪN` · nghỉ 0,85 s · ghi chú gốc: *Trầm, gợi*) -> `voice/locked-2026-12-27/NGUOI_DAN/T083.06_NGUOI_DAN_63e15c961534.wav`
```text
Có lẽ vì điều cụ muốn mổ xẻ không phải một chuyện tình đẹp, mà là những gì xảy ra khi tình yêu đụng phải luân lý và hoàn cảnh. Dù vậy, nói thật, tôi vẫn muốn được thấy thêm một chút quá trình ấy.
```

**`T083.07`** (`NGƯỜI DẪN` · nghỉ 0,55 s · `[dryly]` · ghi chú gốc: *Tỉnh bơ, bất ngờ*) -> `voice/locked-2026-12-27/NGUOI_DAN/T083.07_NGUOI_DAN_bb42c85f4928.wav`
```text
[dryly] Đến đây tôi cũng hơi bất ngờ.
```

**`T083.08`** (`NGƯỜI DẪN` · nghỉ 0,55 s · ghi chú gốc: *Trò chuyện với khán giả*) -> `voice/locked-2026-12-27/NGUOI_DAN/T083.08_NGUOI_DAN_1f9d73ed8fea.wav`
```text
Từ đầu cứ tưởng Lưu là kiểu thanh niên nghiêm túc, sách vở đầy mình, nói chuyện đâu ra đấy.
```

**`T083.09`** (`NGƯỜI DẪN` · nghỉ 0,55 s · `[dryly]` · ghi chú gốc: *Deadpan, hài*) -> `voice/locked-2026-12-27/NGUOI_DAN/T083.09_NGUOI_DAN_ad73d223de4a.wav`
```text
[dryly] Ai ngờ Huyền mới hỏi có mấy câu, anh đã khóc như mưa.
```

**`T083.10`** (`NGƯỜI DẪN` · nghỉ 0,55 s · `[sarcastic]` · ghi chú gốc: *Trào phúng Gen Z*) -> `voice/locked-2026-12-27/NGUOI_DAN/T083.10_NGUOI_DAN_01849ca59bbd.wav`
```text
[sarcastic, chuckles] Đúng là kiểu sinh viên Bách khoa điển hình. Đại số tuyến tính thì bảy điểm, nhưng đến bài toán tình cảm là bắt đầu vô nghiệm.
```

**`T083.11`** (`NGƯỜI DẪN` · nghỉ 0,55 s · `[warmly]` · ghi chú gốc: *Chậm lại, đồng cảm*) -> `voice/locked-2026-12-27/NGUOI_DAN/T083.11_NGUOI_DAN_3e4f4001007a.wav`
```text
[warmly] Nhưng nghĩ lại cũng tội. Anh thích Huyền thật, lại biết rõ mình không nên thích.
```

**`T083.12`** (`NGƯỜI DẪN` · nghỉ 0,55 s · ghi chú gốc: *Trầm*) -> `voice/locked-2026-12-27/NGUOI_DAN/T083.12_NGUOI_DAN_8271e571815e.wav`
```text
Muốn nói thì không dám, muốn thôi thì không được. Dồn nén mãi, đến lúc bị hỏi trúng tim đen thì vỡ trận.
```

**`T083.13`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[wryly]` · ghi chú gốc: *Ấm, punchline nhẹ*) -> `voice/locked-2026-12-27/NGUOI_DAN/T083.13_NGUOI_DAN_fa95feddaa32.wav`
```text
[wryly] Mà thôi, người ta yêu lần đầu, có ai được phát sẵn đáp án đâu.
```

**`T083.14`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[quietly]` · ghi chú gốc: *Trầm, payoff cảnh*) -> `voice/locked-2026-12-27/NGUOI_DAN/T083.14_NGUOI_DAN_421ab34c5df1.wav`
```text
[quietly] Từ bữa ấy, Huyền lúc nào cũng bần thần. Cô không còn sống những cuộc vui với bạn, những cuộc vui Lưu không ưa.
```

**`T083.15`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[low, steady]` · ghi chú gốc: *Sắc lạnh, hook*) -> `voice/locked-2026-12-27/NGUOI_DAN/T083.15_NGUOI_DAN_e665a3e4305a.wav`
```text
[low, steady] Lưu và Huyền hết sức tránh nhau. Nhưng càng chạy xa ái tình bao nhiêu… lại càng bị ái tình đuổi theo rất gấp.
```

**`T084`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[dryly]` · ghi chú gốc: *Deadpan, đóng hồ sơ*) -> `voice/locked-2026-12-27/NGUOI_DAN/T084_NGUOI_DAN_54840e0e68e7.wav`
```text
[dryly] Vậy là thủ phạm bức thư trong hộp lược đã thú nhận. Hồ sơ khép lại. [wryly] Chỉ có điều, người đi tra khảo sắp trở thành nạn nhân của tình ái.
```

### `SC-06` — Càng tránh càng đuổi · `T084.902–T112.01`
**Cổng ngữ cảnh 5 lớp (`voice-director`):**
- *1. Không gian & mic:* Phòng trọ khiêu vũ ồn ào (`T094–T103`, thoáng hơn) → gác chiều nắng nghiêng nhà vắng (`T105.07–T105.10`, tĩnh, vừa mic `[measured]`/`[steady]`) → hành lang tối 3 giờ sáng cạnh phòng cha và vợ bé (`T109.01–T112.01`, cận mic `[low tone]`/`[softly]` — *đổi từ `[whisper]` theo tai owner `2026-12-29`*).
- *2. Thể loại / Safe zone:* Trào phúng văn hóa 1930 (*nhảy đầm/me Tây*, `T096.01–T097`) → kín đáo tuyệt đối, 0 gợi dục/rên thở ở `T101.01`, `T105.07–T109.02`.
- *3. Tâm lý, muốn/giấu & arc:* Huyền vừa khao khát vừa sợ hãi tuổi mới lớn; Ngân hào hứng vô tư; Giáo sư khiêu vũ trơn tru sành sỏi.
- *4. POV / trích lời trực tiếp:* Người kể xen giải thích xã hội học 1930 (`Lục xì`, `me Tây`) rồi thu về rất sát Huyền trong đêm 3 giờ.
- *5. Bàn giao `06`/`06b` & `stability`:* `BGM-44` *worldized* trong tiệc nhảy, rút sạch từ `T105.01`; `T109.02` giữ `withhold` dưới tiếng vách phòng ngủ; target `stability=0.49` (`T098=0.41`, `T109.02/T110=0.42`).
- **Diễn xuất:** Đổi nhịp rõ giữa đám đông tân thời và khoảng lặng riêng tư; giọng bảo vệ khi nói về rung động đầu đời. *(Cấm lặp: Tuyệt đối không rên thở, không gợi dục trực diện ở `T101.01`, `T105.07–T105.10`.)*
- **Âm thanh / nhịp cảnh:** Hành lang vắng, nhạc khiêu vũ xa/muffled, bước chân đêm, ve/dế ngoài cửa.

**`T084.902`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[quietly]` · ghi chú gốc: *Chuyển cảnh văn học*) -> `voice/locked-2026-12-27/NGUOI_DAN/T084.902_NGUOI_DAN_2d8f48088aab.wav`
```text
[quietly] Những ngày sau đó trôi chậm trong căn nhà vắng mẹ. Cổng khép. Hành lang dài. Hai người tránh nhau, mà tiếng bước chân của người kia vẫn nghe rõ hơn mọi âm thanh khác.
```

**`T092`** (`NGƯỜI DẪN` · nghỉ 0,65 s · ghi chú gốc: *Trầm, kể*) -> `voice/locked-2026-12-27/NGUOI_DAN/T092_NGUOI_DAN_dfcf345ba2b7.wav`
```text
Từ bữa ấy, Huyền thay đổi hẳn. Lúc nào cũng buồn buồn, bạn rủ đi chơi cũng lắc đầu, nhất là những cuộc vui Lưu không ưa.
```

**`T093`** (`NGƯỜI DẪN` · nghỉ 0,55 s · `[thoughtful]` · ghi chú gốc: *Đời, tâm lý*) -> `voice/locked-2026-12-27/NGUOI_DAN/T093_NGUOI_DAN_c58172cfcc9d.wav`
```text
[thoughtful] Huyền chưa dám nhận mình thích Lưu, nhưng đã bắt đầu chiều ý anh từ lúc nào chẳng hay.
```

**`T093.01`** (`NGƯỜI DẪN` · nghỉ 0,55 s · `[wryly]` · ghi chú gốc: *Trào phúng nhẹ*) -> `voice/locked-2026-12-27/NGUOI_DAN/T093.01_NGUOI_DAN_4af44f297dab.wav`
```text
[wryly] Hai người cố tránh mặt nhau, dù vẫn sống chung một nhà. Đúng là một tình thế khó xử.
```

**`T093.02`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[thoughtful] → [softly]` · ghi chú gốc: *Ấm, gợi*) -> `voice/locked-2026-12-27/NGUOI_DAN/T093.02_NGUOI_DAN_3f7afb2be431.wav`
```text
[thoughtful] Miệng thì bảo không muốn gặp, mà tai cứ nghe ngóng tiếng bước chân ngoài hành lang. [wryly] Tránh thì tránh… nhưng người ta đi vắng lại thấy thiếu.
```

**`T094`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[conversational] → [curious]` · ghi chú gốc: *Kể, chậm*) -> `voice/locked-2026-12-27/NGUOI_DAN/T094_NGUOI_DAN_9be3b27064fc.wav`
```text
[conversational] Rồi một hôm, Ngân, cô bạn mới của Huyền, rủ cô tới chơi một nơi. [curious] Huyền cứ tưởng là nhà bạn học.
```

**`T094.01`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[measured] → [dryly]` · ghi chú gốc: *Tả cảnh, chậm*) -> `voice/locked-2026-12-27/NGUOI_DAN/T094.01_NGUOI_DAN_24aa4c9cfcde.wav`
```text
[measured] Cửa mở ra, trong phòng đã có mấy anh thanh niên và hai cô gái tân thời, Huỳnh Liên áo vàng lòe, Bích Ngọc đẹp vẻ đầm. Tường treo đầy ảnh mỹ nhân Tây phương khỏa thân. Trong cùng còn một buồng nhỏ chắn màn mỏng, thoáng thấy giường. [dryly] Nhìn là biết chỗ này không chỉ để học.
```

**`T094.02`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[dryly]` · ghi chú gốc: *Deadpan*) -> `voice/locked-2026-12-27/NGUOI_DAN/T094.02_NGUOI_DAN_4fae839fd793.wav`
```text
[dryly] Mang tiếng nhà nữ học sinh, nhìn qua đã thấy giống phòng trọ của đám con trai hơn.
```

**`T095`** (`HUYỀN` · nghỉ 0,55 s · `[confused]` · ghi chú gốc: *Ngơ ngác*) -> `voice/locked-2026-12-27/HUYEN/T095_HUYEN_db06576e3d7c.wav`
```text
[confused] Hai chị này, chị nào là chủ nhà vậy?
```

**`T096`** (`NGÂN` · nghỉ 0,75 s · ghi chú gốc: *Tự nhiên nhất đời*) -> `voice/locked-2026-12-27/NGAN/T096_NGAN_c7b3c25d6f81.wav`
```text
Đây là nhà của mấy anh bạn. Hai chị ấy chỉ đến chơi thôi, có ở đây đâu.
```

**`T096.01`** (`NGƯỜI DẪN` · nghỉ 0,55 s · ghi chú gốc: *Sắc lạnh, bình*) -> `voice/locked-2026-12-27/NGUOI_DAN/T096.01_NGUOI_DAN_51c1a4a42bcd.wav`
```text
Trai gái tân thời lấy danh nghĩa bạn bè, giao hữu để gặp nhau, nhảy đầm, tán tỉnh. Ai cũng hiểu trong đó có ái tình, chỉ là không ai nói thẳng ra.
```

**`T096.02`** (`NGƯỜI DẪN` · nghỉ 0,55 s · `[conversational]` · ghi chú gốc: *Tư liệu đời*) -> `voice/locked-2026-12-27/NGUOI_DAN/T096.02_NGUOI_DAN_a4e9055ced68.wav`
```text
[conversational] Thời đó, nam nữ ôm nhau nhảy đầm là cú sốc — Báo chí tranh cãi đạo đức hàng trăm số, các nhà đạo đức trong xã hội lo các cô gái tân thời mê nhảy rồi sa ngã.
```

**`T096.03`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[dryly]` · ghi chú gốc: *Deadpan, tư liệu*) -> `voice/locked-2026-12-27/NGUOI_DAN/T096.03_NGUOI_DAN_0b5b5cf84bd1.wav`
```text
[dryly] Vũ Trọng Phụng trong Lục xì còn liệt gái nhảy ở các tiệm khiêu vũ là một trong năm loại đĩ: đĩ có giấy, đĩ lậu, cô đào, gái nhảy, và me Tây. Nghe thì gắt, nhưng nó cho thấy xã hội lúc ấy nhìn một điệu nhảy bằng con mắt nào.
```

**`T096.04`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[conversational] → [sober]` · ghi chú gốc: *Giải thích duyên, sắc*) -> `voice/locked-2026-12-27/NGUOI_DAN/T096.04_NGUOI_DAN_c2e6cac7c76b.wav`
```text
[conversational] Chắc nhiều bạn trẻ nghe “me Tây” thấy lạ. Đó là người đàn bà Việt bước vào nhà một người đàn ông Tây, làm vợ, làm lẽ, hay chỉ sống chung một mái nhà. Chưa chắc người đàn bà ấy đã bán mình. [sober] Nhưng miệng đời đã đóng dấu lên trán cô ấy trước cả khi hỏi cô ấy là ai.
```

**`T097.901`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[wryly]` · ghi chú gốc: *CH-9 tả cảnh*) -> `voice/locked-2026-12-27/NGUOI_DAN/T097.901_NGUOI_DAN_0a88ca0fedc0.wav`
```text
[wryly] Ngân đỏ mặt thú thật. Cô đã lén học nhảy đầm.
```

**`T097`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[dryly] → [sarcastic] → [wryly]` · ghi chú gốc: *Trào phúng*) -> `voice/locked-2026-12-27/NGUOI_DAN/T097_NGUOI_DAN_2e16e6d91986.wav`
```text
[dryly] Trong phòng hôm ấy, cả bọn lại cãi nhau đúng chuyện người lớn ngoài kia đang cãi: khiêu vũ có dâm không? Các cụ bảo dâm ô, thanh niên bảo mỹ thuật. [sarcastic] Nếu nhảy là dâm thì cả châu Âu dâm mấy nghìn năm rồi à? [wryly] Nghe cũng có lý. Chỉ là mỹ thuật gì mà ôm eo, chạm đùi, thở gấp theo nhạc, ranh giới với ham muốn hơi mỏng.
```

**`T098`** (`NGÂN` · nghỉ 0,45 s · `[excited]` · ghi chú gốc: *Vật nài*) -> `voice/locked-2026-12-27/NGAN/T098_NGAN_edcfb37ab488.wav`
```text
[excited] Huyền, ra thử một bài đi! Đừng ngồi nhìn nữa — Nhảy được rồi nghe nhạc là người nhẹ bẫng như đi trên mây ấy, hay lắm!
```

**`T098.01`** (`NGƯỜI DẪN` · nghỉ 0,55 s · `[dryly]` · ghi chú gốc: *Giới thiệu, deadpan*) -> `voice/locked-2026-12-27/NGUOI_DAN/T098.01_NGUOI_DAN_32b50d140c11.wav`
```text
[dryly] Huyền nhảy với Ngân được mấy bước thì chạm giày nhau, luống cuống đứng im, Ngân cười rũ rượi. Đúng lúc ấy một anh thanh niên mới đến, người cả bọn gọi là giáo sư khiêu vũ, bước tới mời Huyền.
```

**`T099`** (`GIÁO SƯ KHIÊU VŨ` · nghỉ 0,55 s · `[smooth] → [mischievously]` · ghi chú gốc: *Kính cẩn, chim gái*) -> `voice/locked-2026-12-27/GIAO_SU_KHIEU_VU/T099_GIAO_SU_KHIEU_VU_f5f1e17e550d.wav`
```text
[smooth] Thưa quý nương, Ngân mới chỉ là học trò của tôi mà thôi, đã luyện tập cho ai thế nào được! [mischievously] Xin quý nương theo tôi, tôi ăng-tre-nê mười phút thì quý nương sẽ hiểu rõ cái mỹ thuật tối cao của nhảy đầm.
```

**`T100`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[measured] → [thoughtful]` · ghi chú gốc: *Chậm, gợi cảm tinh tế*) -> `voice/locked-2026-12-27/NGUOI_DAN/T100_NGUOI_DAN_08edd7bccb01.wav`
```text
[measured] Huyền chưa kịp chối, anh ta đã cầm tay cô, ôm ngang lưng, bước theo nhịp nhạc. [thoughtful] Má cô đỏ bừng, cả người như có điện chạy qua, đầu óc mụ mị đi.
```

**`T101`** (`NGƯỜI DẪN` · nghỉ 0,65 s · ghi chú gốc: *Sắc lạnh*) -> `voice/locked-2026-12-27/NGUOI_DAN/T101_NGUOI_DAN_2653c96b5159.wav`
```text
Cảm giác ấy chưa hẳn là khoái lạc, nhưng thật đến đáng sợ. Nửa đùa nửa thật, càng nhảy càng tăng. Huyền gục đầu vào vai anh ta để giấu mặt, sợ mấy cô kia nhìn qua là biết ngay cô đang cảm thấy gì.
```

**`T101.01`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[quietly]` · ghi chú gốc: *Chậm, gợi*) -> `voice/locked-2026-12-27/NGUOI_DAN/T101.01_NGUOI_DAN_84751635c1a3.wav`
```text
[quietly] Giáo sư khiêu vũ nắm chặt tay Huyền, ôm khít lưng cô, môi mấp máy như muốn xin một cái hôn, mắt đờ đẫn. Huyền rùng mình, đứng đờ người ra. Anh ta buông cô ra, ngồi xuống ghế thở gấp. Huyền về ngồi cạnh Ngân, mặt vẫn đỏ bừng mãi không nguôi.
```

**`T102`** (`GIÁO SƯ KHIÊU VŨ` · nghỉ 0,55 s · `[smooth]` · ghi chú gốc: *Chữa thẹn*) -> `voice/locked-2026-12-27/GIAO_SU_KHIEU_VU/T102_GIAO_SU_KHIEU_VU_792645bcae5e.wav`
```text
[smooth] Hoài của! Đương dẻo bước thì quý nương lại đứng lại! Cô có khuynh hướng về khiêu vũ lắm, chắc cô đã có tập nhảy vài bận thì mới có những bước chân ngọt đến như thế được.
```

**`T103`** (`HUYỀN` · nghỉ 0,55 s · `[surprised]` · ghi chú gốc: *Đỏ mặt, cãi*) -> `voice/locked-2026-12-27/HUYEN/T103_HUYEN_a6d824ab0c37.wav`
```text
[surprised] Không, tôi đã tập nhảy bao giờ đâu!
```

**`T104`** (`NGƯỜI DẪN` · nghỉ 0,65 s · ghi chú gốc: *Trầm, tâm lý*) -> `voice/locked-2026-12-27/NGUOI_DAN/T104_NGUOI_DAN_c2eb93352d51.wav`
```text
Hôm ấy, cảm giác tê mê quay lại. Ham muốn lúc trước tưởng đã nguội như than dưới tro, nay bị một điệu nhảy khêu lên, cháy lại còn mạnh hơn.
```

**`T105`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[thoughtful] → [wryly]` · ghi chú gốc: *Sắc, đời*) -> `voice/locked-2026-12-27/NGUOI_DAN/T105_NGUOI_DAN_cf36b0a3fda6.wav`
```text
[thoughtful] Nhắm mắt lại, Huyền chỉ mơ được Lưu ôm trong lòng. Cô tự nhủ anh là chồng mình rồi, tưởng tượng với chồng thì có gì sai. [wryly] Lý luận nghe rất xuôi, chỉ là nó xuôi đúng hướng ham muốn muốn đi.
```

**`T105.01`** (`NGƯỜI DẪN` · nghỉ 0,55 s · ghi chú gốc: *Bình, đồng cảm*) -> `voice/locked-2026-12-27/NGUOI_DAN/T105.01_NGUOI_DAN_a8bf97af4a04.wav`
```text
Tui nghĩ khán giả ai cũng từng trải qua lần đầu cảm xúc như thế. Một cái chạm tay, một điệu nhạc, một người đứng quá gần, tự nhiên cơ thể mình biết trước cả đầu óc.
```

**`T105.02`** (`NGƯỜI DẪN` · nghỉ 0,55 s · `[measured]` · ghi chú gốc: *Bình, trầm*) -> `voice/locked-2026-12-27/NGUOI_DAN/T105.02_NGUOI_DAN_f7b0b4aba146.wav`
```text
[measured] Hồi ấy, chẳng ai dạy Huyền phải hiểu những rung động đầu đời như thế nào. Người lớn chỉ biết cấm, biết mắng, rồi bảo con gái phải ngoan.
```

**`T105.03`** (`NGƯỜI DẪN` · nghỉ 0,55 s · `[conversational] → [thoughtful]` · ghi chú gốc: *Bình, đồng cảm*) -> `voice/locked-2026-12-27/NGUOI_DAN/T105.03_NGUOI_DAN_33b7b7e5c52b.wav`
```text
[conversational] Mà tuổi mới lớn lạ lắm. Có những cảm giác đến trước cả khi người ta đủ khôn để hiểu chúng. [thoughtful] Vừa tò mò, vừa sợ hãi, vừa muốn tin rằng điều mình đang cảm thấy là đúng.
```

**`T105.04`** (`NGƯỜI DẪN` · nghỉ 0,55 s · ghi chú gốc: *Bình, tâm lý*) -> `voice/locked-2026-12-27/NGUOI_DAN/T105.04_NGUOI_DAN_785249f11bb1.wav`
```text
Huyền cũng vậy. Cô chưa phân biệt nổi đâu là tình yêu, đâu là ham muốn, đâu chỉ là nỗi khao khát được một người thương mình.
```

**`T105.05`** (`NGƯỜI DẪN` · nghỉ 0,55 s · `[wryly]` · ghi chú gốc: *Bình, ngây thơ*) -> `voice/locked-2026-12-27/NGUOI_DAN/T105.05_NGUOI_DAN_ce8a8616da5e.wav`
```text
[wryly] Thế là cô tự tìm cho mình một lời giải thích dễ chịu nhất: anh là chồng mình rồi. Nghe thì ngây thơ.
```

**`T105.06`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[thoughtful]` · ghi chú gốc: *Bình, chốt*) -> `voice/locked-2026-12-27/NGUOI_DAN/T105.06_NGUOI_DAN_2064a3aba691.wav`
```text
[thoughtful] Nhưng đôi khi, người ta tự dối mình không phải vì muốn làm điều sai — mà vì chẳng biết phải đối diện với lòng mình thế nào.
```

**`T105.07`** (`NGƯỜI DẪN` · nghỉ 0,55 s · `[measured]` · ghi chú gốc: *Mở chậm*) -> `voice/locked-2026-12-27/NGUOI_DAN/T105.07_NGUOI_DAN_37ba375d7e50.wav`
```text
[measured] Chiều hôm sau, nhà vắng. Cha và vợ bé đi chơi, Lưu và anh cả đi xem chớp bóng. Huyền một mình trên gác rộng.
```

**`T105.08`** (`NGƯỜI DẪN` · nghỉ 0,55 s · `[steady]` · ghi chú gốc: *Mở chậm, vật chứng*) -> `voice/locked-2026-12-27/NGUOI_DAN/T105.08_NGUOI_DAN_f3b818bf8bc3.wav`
```text
[steady] Cô lục cặp sách anh tìm bút chì chép kiểu áo. Cặp sách phồng lên, rút một quyển sách ra, một tập ảnh giấy rơi tung tóe xuống sàn.
```

**`T105.09`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[quietly]` · ghi chú gốc: *Tinh tế, ẩn dụ*) -> `voice/locked-2026-12-27/NGUOI_DAN/T105.09_NGUOI_DAN_5b2dc6ae0f1e.wav`
```text
[steady] Huyền nhặt lên. Những người đàn bà Tây phương trong ảnh không mặc gì để che. Mặt cô nóng bừng, tim đập mạnh, như vừa mở nhầm một cánh cửa không nên mở.
```

**`T105.10`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[low tone]` · ghi chú gốc: *Chậm, ám*) -> `voice/locked-2026-12-27/NGUOI_DAN/T105.10_NGUOI_DAN_74488944c410.wav`
```text
[low tone] Cô ngồi bên cửa sổ nắng nghiêng, xem mãi không dứt ra được. Càng xem… cánh cửa ấy càng không khép lại.
```

**`T108`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[quietly]` · ghi chú gốc: *Trầm*) -> `voice/locked-2026-12-27/NGUOI_DAN/T108_NGUOI_DAN_609b93704490.wav`
```text
[low tone] Xem xong cô lại xấu hổ, tự thấy mình hư, vội cất ảnh vào cặp. Nhưng ảnh không chịu ở trong cặp, nó chui theo vào chăn. Nhắm mắt lại vẫn thấy chiếu đi chiếu lại. Cô cắn ngón tay, úp mặt xuống gối, mãi mới mệt lả thiếp đi.
```

**`T109`** (`NGƯỜI DẪN` · nghỉ 0,65 s · ghi chú gốc: *Chậm, đêm*) -> `voice/locked-2026-12-27/NGUOI_DAN/T109_NGUOI_DAN_c31ba5c36eb0.wav`
```text
Huyền thiếp đi lúc nào không biết. Trong mơ toàn những hình ảnh chập chờn, nóng hổi, đáng sợ. Rồi cô tỉnh dậy.
```

**`T109.01`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[low tone]` · ghi chú gốc: *Đêm, đồng hồ*) -> `voice/locked-2026-12-27/NGUOI_DAN/T109.01_NGUOI_DAN_ddfe32bc917d.wav`
```text
[low tone] Đồng hồ dưới nhà điểm ba giờ đêm. Căn gác tối om. Huyền nằm im, nghe tiếng tim mình đập trong chăn.
```

**`T109.02`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[slightly hushed]` · ghi chú gốc: *Qua vách, chậm* — hạ nhẹ từ `[low tone]` theo tai owner `2026-12-29`) -> `voice/locked-2026-12-27/NGUOI_DAN/T109.02_NGUOI_DAN_166075eb116b.wav`
```text
[low tone] Sau vách gỗ là phòng cha với vợ bé. [slightly hushed] Tiếng hôn rất khẽ. Tiếng thở gấp. Giường lò xo rung lên từng hồi… như cả không gian bị ái tình của người lớn chiếm hết.
```

**`T110`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[low tone]` · ghi chú gốc: *Trầm, rón rén*) -> `voice/locked-2026-12-27/NGUOI_DAN/T110_NGUOI_DAN_7b68db5051f9.wav`
```text
Huyền thở dài… Cô rón rén xuống giường, xỏ dép, lần mò xuống thang như tên trộm trong chính nhà mình.
```

**`T110.01`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[quietly]` · ghi chú gốc: *Trăng, chờ*) -> `voice/locked-2026-12-27/NGUOI_DAN/T110.01_NGUOI_DAN_c79f15ddc4eb.wav`
```text
[quietly] Qua sân, cô trốn vào phòng học của anh, kéo ghế ra cửa sổ ngồi nhìn trăng sao, như tìm một khoảng trời sạch để thở. Mệt lắm rồi mà không dám quay về giường, vì sau vách gỗ, đêm của người lớn vẫn chưa chịu ngủ.
```

**`T111`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[low tone]` · ghi chú gốc: *Hook, chậm*) -> `voice/locked-2026-12-27/NGUOI_DAN/T111_NGUOI_DAN_5e7f54f1d72a.wav`
```text
[low tone] Rồi có tiếng người từ gác trên đi xuống. Bước chân chậm, ngập ngừng… như cũng đang chạy trốn một điều gì sau vách gỗ.
```

**`T111.01`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[low tone]` · ghi chú gốc: *Hồi hộp, xấu hổ*) -> `voice/locked-2026-12-27/NGUOI_DAN/T111.01_NGUOI_DAN_8dda91e4024c.wav`
```text
[low tone] Huyền khựng lại, mặt nóng bừng. Cô sợ người ấy biết vì sao mình ngồi đây. Sợ hơn nữa… người ấy cũng đang chạy trốn tiếng ái tình sau vách như mình.
```

**`T112`** (`LƯU` · nghỉ 0,85 s · `[low tone]` · ghi chú gốc: *Ngạc nhiên, khẽ*) -> `voice/locked-2026-12-27/LUU/T112_LUU_23e4a79fb19a.wav`
```text
[low tone, curious] Huyền ngồi đấy à?
```

**`T112.01`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[measured]` · ghi chú gốc: *Chuyển cảnh, tả*) -> `voice/locked-2026-12-27/NGUOI_DAN/T112.01_NGUOI_DAN_8b7d6da79b8e.wav`
```text
[measured] Huyền quay lại. Lưu đứng ngoài ngưỡng cửa phòng học, áo the đen sờn, ôm sách trước ngực như một tấm khiên. Trăng đổ qua sân gạch, chia căn phòng thành hai nửa sáng tối. Huyền ngồi một bên vệt trăng, Lưu đứng bên kia… cả hai đều không dám bước qua trước.
```

### `SC-07` — Đêm trăng, những câu hỏi · `T112.902–T132.02`
**Cổng ngữ cảnh 5 lớp (`voice-director`):**
- *1. Không gian & mic:* Phòng học đêm trăng yên tĩnh, chỉ mùi sách cũ và côn trùng (rất gần mic: `[softly]`, `[low tone]`, `[quietly]` toàn bộ đoạn đối thoại & cao trào!).
- *2. Thể loại / Safe zone:* Thân mật tiết chế, trang trọng, 0 hài, 0 gợi dục trực diện; neo biểu tượng **`T129` *"Nửa trang trắng… không một chữ."* **
- *3. Tâm lý, muốn/giấu & arc:* Huyền bước qua phòng vệ sang chủ động chọn yêu (khác hẳn `SC-01` sau này); Lưu hạ bỏ mặt nạ đạo đức, thành thật vụng về.
- *4. POV / trích lời trực tiếp:* Người kể hạ giọng như người đọc lại đúng nửa trang trắng trong nhật ký — không phán xét, không sến.
- *5. Bàn giao `06`/`06b` & `stability`:* `BGM-45` thưa rút về `0` khi cửa khép `KF04`, dế `SFX-72` + room tone `−44 LUFS`; `T132.02` mở nhịp khẩn (`SFX-99` sáng); target **`stability=0.40`** (peak `T128=0.36`, `T129=0.38`, `T132.02=0.54`).
- **Diễn xuất:** Chậm, rõ chữ, chân thành không kịch; tăng nhẹ nhịp lo âu ở 2 câu hook cuối cảnh. *(Cấm lặp: Không gợi dục, không lãng mạn hóa sến súa, không tag cười trong toàn cảnh.)*
- **Âm thanh / nhịp cảnh:** Trăng đêm, côn trùng, ghế gỗ kéo nhẹ, sáng chim/nắng, tiếng guốc mẹ gấp cuối cảnh.

**`T112.902`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[low tone]` · ghi chú gốc: *Chuyển cảnh văn học*) -> `voice/locked-2026-12-27/NGUOI_DAN/T112.902_NGUOI_DAN_69c45b47b2d0.wav`
```text
Đêm xuống. Trăng đổ qua sân gạch. Phòng học chỉ còn mùi sách cũ và tiếng côn trùng ngoài cửa sổ.
```

**`T113`** (`HUYỀN` · nghỉ 0,45 s · `[guarded]` · ghi chú gốc: *Lạnh, hơi châm chọc*) -> `voice/locked-2026-12-27/HUYEN/T113_HUYEN_2debfc0296de.wav`
```text
[guarded slight] Anh đứng đấy làm gì? Lại định xem em có làm điều gì hư hỏng không à?
```

**`T114`** (`LƯU` · nghỉ 0,55 s · `[quietly]` · ghi chú gốc: *Ngập ngừng, mệt mỏi*) -> `voice/locked-2026-12-27/LUU/T114_LUU_ade250640991.wav`
```text
Anh không ngủ được. Trên gác ồn quá.
```

**`T115`** (`NGƯỜI DẪN` · nghỉ 0,65 s · ghi chú gốc: *Trầm, chậm*) -> `voice/locked-2026-12-27/NGUOI_DAN/T115_NGUOI_DAN_0b3835e1ce82.wav`
```text
Hai người cùng không ngủ được, lại gặp nhau trong phòng học. Ngoài sân, trăng sáng. Trong nhà, những chuyện người lớn vẫn chưa chịu yên.
```

**`T116`** (`HUYỀN` · nghỉ 0,55 s · `[guarded]` · ghi chú gốc: *Bình thản, sắc lạnh, nhìn thẳng*) -> `voice/locked-2026-12-27/HUYEN/T116_HUYEN_4f4ade1115ae.wav`
```text
[guarded] Hôm trước anh bảo thương em đến khổ sở… Em hỏi thật, anh thương em, hay anh chỉ không chịu nổi chuyện em chẳng thuộc về anh?
```

**`T117`** (`LƯU` · nghỉ 0,75 s · `[quietly] → [softly]` · ghi chú gốc: *Trầm, nghẹn nhẹ, nhìn thẳng*) -> `voice/locked-2026-12-27/LUU/T117_LUU_9ed1bd6b0ab4.wav`
```text
Anh không dám nhận lòng mình hoàn toàn cao thượng. Anh có ghen, có ích kỷ, có muốn giữ em cho riêng mình. [softly] Nhưng thương một người đâu có nghĩa là được quyền sở hữu người ấy. Điều đó… anh hiểu hơi muộn.
```

**`T118`** (`HUYỀN` · nghỉ 0,55 s · `[guarded]` · ghi chú gốc: *Cười nhạt, sắc*) -> `voice/locked-2026-12-27/HUYEN/T118_HUYEN_4f4f2fed2ffc.wav`
```text
[guarded] Để mong em về, hay để có người mà mắng?
```

**`T119`** (`LƯU` · nghỉ 0,65 s · `[quietly, weary]` · ghi chú gốc: *Khựng lại, nhận lỗi*) -> `voice/locked-2026-12-27/LUU/T119_LUU_4846e51334b0.wav`
```text
[quietly, weary] Có lẽ cả hai… Anh đã nhiều lần lấy cớ khuyên em, trong khi thật ra anh ghen.
```

**`T120`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[thoughtful]` · ghi chú gốc: *Tỉnh bơ, trào phúng nhẹ*) -> `voice/locked-2026-12-27/NGUOI_DAN/T120_NGUOI_DAN_db4aff55f248.wav`
```text
[thoughtful] Một lời thú nhận chẳng lấy gì làm vẻ vang. Nhưng ít ra, lần này Lưu không đem đạo đức ra làm bình phong cho lòng ghen của mình.
```

**`T121`** (`HUYỀN` · nghỉ 0,55 s · `[quietly]` · ghi chú gốc: *Dịu đi một chút, vẫn dè chừng*) -> `voice/locked-2026-12-27/HUYEN/T121_HUYEN_b2daaf1db7ff.wav`
```text
[quietly] Anh ghen thì cứ nói là ghen. Sao lại bảo em hư? Anh có biết những lời ấy làm em ghét anh thế nào không?
```

**`T122`** (`LƯU` · nghỉ 0,65 s · `[gentle, close]` · ghi chú gốc: *Nhỏ, hổ thẹn*) -> `voice/locked-2026-12-27/LUU/T122_LUU_3f24ad275217.wav`
```text
[gentle] Anh biết… Bây giờ thì biết. Anh xin lỗi em.
```

**`T123`** (`HUYỀN` · nghỉ 0,55 s · `[guarded]` · ghi chú gốc: *Ngừng một nhịp, hỏi khẽ*) -> `voice/locked-2026-12-27/HUYEN/T123_HUYEN_b64b843ff13f.wav`
```text
[guarded] Thế nếu em vẫn cứ như bây giờ? Vẫn thích đi chơi, thích mặc đẹp, thích cãi lại anh?
```

**`T124`** (`LƯU` · nghỉ 0,65 s · `[gentle, close]` · ghi chú gốc: *Chậm, vụng về*) -> `voice/locked-2026-12-27/LUU/T124_LUU_98cb7fe2c261.wav`
```text
[gentle] Anh không dám nói mình sẽ chẳng bao giờ khó chịu… Nhưng anh sẽ cố đừng lấy cái khó chịu của mình mà bắt em phải đổi khác.
```

**`T124.01`** (`HUYỀN` · nghỉ 0,65 s · `[gentle, close]` · ghi chú gốc: *Nửa đùa, nửa thật, dịu giọng*) -> `voice/locked-2026-12-27/HUYEN/T124.01_HUYEN_66262720e57d.wav`
```text
[gentle, close] Nghe cũng được đấy… nhưng anh nhớ lấy lời. Em không dễ bảo như anh tưởng đâu.
```

**`T124.02`** (`HUYỀN` · nghỉ 0,75 s · `[gentle, close]` · ghi chú gốc: *Hóm hỉnh nhẹ, chủ động mở lòng*) -> `voice/locked-2026-12-27/HUYEN/T124.02_HUYEN_bbdbd14f435b.wav`
```text
[gentle, close] Thế thì anh ngồi xuống đi. Đứng đấy mãi, trông cứ như sắp bắt lỗi em lần nữa.
```

**`T124.025`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[quietly]` · ghi chú gốc: *Tả, chậm*) -> `voice/locked-2026-12-27/NGUOI_DAN/T124.025_NGUOI_DAN_0695b5fcf494.wav`
```text
[quietly] Lưu thoáng ngạc nhiên, đặt sách xuống bàn rồi kéo ghế ngồi đối diện Huyền, giữ khoảng cách vừa phải. Huyền nhìn anh khẽ mỉm cười, ánh trăng trải dài giữa hai chiếc ghế.
```

**`T124.03`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[gentle, close]` · ghi chú gốc: *Trầm, ấm, chậm*) -> `voice/locked-2026-12-27/NGUOI_DAN/T124.03_NGUOI_DAN_5d7c24f906de.wav`
```text
[gentle, close] Lưu ngồi xuống. Huyền không tránh ánh mắt anh nữa. Cô vẫn chưa biết những lời vừa nghe có đáng tin hay không… nhưng ít nhất, đêm ấy, cô muốn nghe anh nói tiếp.
```

**`T125`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[low tone]` · ghi chú gốc: *Chậm, gợi*) -> `voice/locked-2026-12-27/NGUOI_DAN/T125_NGUOI_DAN_820f046c1827.wav`
```text
[low tone] Huyền nhìn Lưu rất lâu. Cô đã thách thức đủ rồi, thử lòng đủ rồi. Giờ chỉ còn một câu hỏi không nói thành lời: anh có dám ở lại với em không, ngay cả khi em không ngoan?
```

**`T126`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[gentle, close]` · ghi chú gốc: *Tinh tế, thân mật*) -> `voice/locked-2026-12-27/NGUOI_DAN/T126_NGUOI_DAN_89475b9f488f.wav`
```text
[gentle, close] Cô đặt tay lên tay anh. Lưu khựng lại, như sợ chỉ một cử động mạnh sẽ làm vỡ mất khoảnh khắc này. Rồi anh nắm lấy tay cô, run run, kéo cô đứng dậy khỏi ghế mây.
```

**`T127`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[quietly]` · ghi chú gốc: *Ẩn dụ, chậm*) -> `voice/locked-2026-12-27/NGUOI_DAN/T127_NGUOI_DAN_8cd996df8ac6.wav`
```text
[quietly] Ánh trăng vẫn trải dài giữa hai chiếc ghế, nhưng Huyền bước qua vệt sáng ấy. Bước qua cái tên anh em họ, qua lời dặn con gái phải ngoan, qua cả nỗi sợ bị gọi là đồ đĩ.
```

**`T128`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[gentle, close] → [slightly hushed] → [tender] → [slightly hushed]` · ghi chú gốc: *Gợi cảm tinh tế* · bỏ `[softly]` đầu câu & neo lại nhẹ sau dấu chấm theo tai owner `2026-12-29`) -> `voice/locked-2026-12-27/NGUOI_DAN/T128_NGUOI_DAN_6eeaecd64f86.wav`
```text
[gentle, close] Họ nói những câu không đầu không cuối, càng nói càng nhỏ. [slightly hushed] Tay Lưu khẽ chạm vào cổ tay Huyền, chỗ mạch đập nhanh đến mức anh cảm nhận được. Hơi ấm từ bàn tay anh lan chậm… [tender] Lưu ôm cô vào lòng. Ánh trăng lướt trên cổ Huyền, trên môi son còn nguyên từ buổi chiều, xuống bờ vai vừa lộ khi tóc đen dài trượt sang một bên và đường cong eo thon dưới lớp áo mỏng. [slightly hushed] Anh nhìn Huyền như nhìn một quyển sách không dám mở, cũng chẳng muốn đóng: mở sợ rách những trang đầu đời cô, đóng thì cả đời không biết trong ấy viết gì.
```

**`T129`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[low tone] → [softly] → [quietly]` · ghi chú gốc: *Chậm, fade* · **cần regen WAV sau sửa `2026-12-29`**) -> `voice/locked-2026-12-27/NGUOI_DAN/T129_NGUOI_DAN_02d0e6b9c0c7.wav`
```text
[tender] Họ không còn nói gì nữa. Chỉ có nhịp thở của cả hai dần không còn đều. Ngoài sân, trăng vẫn sáng. Tà áo mỏng bay nhẹ rồi yên. Trong phòng học, bóng hai người trên vách chậm rãi nhập làm một. [softly] Rồi trong cuốn nhật ký Huyền trao cho tôi, cô bỏ trống nửa trang cho đêm ấy. Nửa trang trắng… không một chữ. [quietly] Có những đêm, chữ nghĩa đứng ngoài cửa như người thừa. Cô chỉ để lại nửa trang trắng, như một ký ức cô chỉ muốn giữ cho riêng mình.
```

**`T129.901`** (`NGƯỜI DẪN` · nghỉ 0,65 s · ghi chú gốc: *CH-9 tả cảnh*) -> `voice/locked-2026-12-27/NGUOI_DAN/T129.901_NGUOI_DAN_69d8aaa551f5.wav`
```text
Sáng hôm sau, Huyền ôm bụng dưới, mặt tái đi. Ngoài cửa, Lưu đứng đó. Anh không dám bước vào.
```

**`T130`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[quietly] → [thoughtful] → [curious]` · ghi chú gốc: *Trầm, hậu quả*) -> `voice/locked-2026-12-27/NGUOI_DAN/T130_NGUOI_DAN_b99c2a85ba83.wav`
```text
[quietly] Huyền soi gương rất lâu. Vẫn gương mặt ấy, vẫn đôi mắt ấy, mà cô cứ thấy mình khác rồi. [thoughtful] Đau một chút, sợ một chút, xấu hổ một chút, rồi lại tự hỏi: [curious] mình có hư không, hay mình chỉ vừa lớn lên theo cách không ai chịu dạy?
```

**`T131`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[gentle, reflective]` · ghi chú gốc: *Sắc, chốt*) -> `voice/locked-2026-12-27/NGUOI_DAN/T131_NGUOI_DAN_8f13d407163f.wav`
```text
[gentle, reflective] Tui nghĩ nhiều cô gái từng có buổi sáng như thế. Không hẳn hối hận, cũng chưa chắc hạnh phúc. Chỉ là nằm im nghe tim mình đập, vừa muốn người ấy nhắn một câu tử tế, vừa sợ nếu người ta quay lưng thì mình biết giấu mặt vào đâu.
```

**`T132`** (`NGƯỜI DẪN` · nghỉ 0,85 s · ghi chú gốc: *Hook*) -> `voice/locked-2026-12-27/NGUOI_DAN/T132_NGUOI_DAN_3794aba9a520.wav`
```text
Huyền cũng vậy. Cô không sợ đêm qua bằng sợ sáng nay phải đối diện với mọi người. Sợ cha mẹ biết, sợ Lưu đổi khác. Còn chuyện ngoan hay hư, Huyền đã chán nghe người khác chấm điểm đời mình rồi.
```

**`T132.01`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[urgent]` · ghi chú gốc: *Hook, kịch tính*) -> `voice/locked-2026-12-27/NGUOI_DAN/T132.01_NGUOI_DAN_d7babff15de6.wav`
```text
Đúng lúc Huyền còn chưa biết phải nhìn Lưu thế nào sáng nay, ngoài cổng bỗng có tiếng xe kéo phanh lại. Tiếng guốc mẹ Huyền từ quê trở về, gấp gáp qua sân gạch.
```

**`T132.02`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[flatly]` · ghi chú gốc: *Hook, tin dữ*) -> `voice/locked-2026-12-27/NGUOI_DAN/T132.02_NGUOI_DAN_2dd36fc6c39c.wav`
```text
[flatly] Mẹ không về một mình… Bà mang theo một tin cả nhà đã giấu Huyền: nhà cậu Kim đã sang hỏi cưới, và cha cô đã gật đầu.
```

### `SC-08` — Ba hôm trước ngày cưới · `T132.03–T153.03` [NO-HUMOR ZONE]
**Cổng ngữ cảnh 5 lớp (`voice-director`):**
- *1. Không gian & mic:* Phòng học nắng sớm → mâm cơm tối ngột ngạt → phòng ngủ cài then (cận mic `hushed`/`whisper`, mẹ gọi khẽ qua cửa ở `T149`).
- *2. Thể loại / Safe zone:* **Vùng nghiêm không hài/cười/mỉa/excited bắt đầu TỪ `T144` TỚI HẾT CẢNH** (xem `§1b` & `§3a`). Đoạn châm biếm `xi-vi/Tin-đơ` (`T137.02–T137.04`) và câu trêu nhẹ (`T133.03`) nằm trước vùng này và chỉ chĩa vào ông phán / nhịp hy vọng ngắn ngủi.
- *3. Tâm lý, muốn/giấu & arc:* Lưu tuyệt vọng bất lực; Huyền từ hy vọng ngây thơ (`T133.01–T133.03`) rơi thẳng xuống câm lặng chết lặng (`T150–T153.03`); Cha lạnh cứng bảo vệ thể diện.
- *4. POV / trích lời trực tiếp:* Từ `T144`, người kể rút hẳn cảm xúc bi lụy — đọc phẳng (`[flatly]`, `[hollow]`) để sức nặng tự cắt.
- *5. Bàn giao `06`/`06b` & `stability`:* `BGM-37` cắt cứng trước `T144`; đêm mưa mái `SFX-86`, đập bàn `SFX-132`, kéo cắt gấm `SFX-105`; target `stability=0.55` (`T140=0.62`, `T149=0.38`, `T152=0.60`).
- **Diễn xuất:** Đi thẳng, tiết chế tối đa từ giữa cảnh trở đi; để khoảng lặng và kỷ niệm tự cứa vào người nghe. *(Cấm lặp: CẤM tag cười/mỉa/hài từ `T144` đến hết cảnh; không khóc rung/kịch hóa ở `T150` — đọc phẳng đau hơn.)*
- **Âm thanh / nhịp cảnh:** Nắng phòng học, hộp thư cổng, sính lễ ồn ào đối lập phòng cài then, kéo cắt vải cưới, room tone đêm.

**`T132.03`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[measured]` · ghi chú gốc: *Chuyển cảnh 07→08*) -> `voice/locked-2026-12-27/NGUOI_DAN/T132.03_NGUOI_DAN_16738ba8f079.wav`
```text
[measured] Đêm trăng qua đi, nắng sáng tràn vào phòng học. Huyền và Lưu không còn chỉ hỏi nhau thương là gì nữa. Họ bắt đầu tính chuyện sống thế nào, trốn ra sao, và nếu nhà này biết chuyện thì còn đường nào để đi.
```

**`T133`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[quietly] → [softly]` · ghi chú gốc: *Chậm, bàn trốn*) -> `voice/locked-2026-12-27/NGUOI_DAN/T133_NGUOI_DAN_2c4cabf1b5f9.wav`
```text
[quietly] Sáng hôm sau, phòng học đầy nắng, sách sờn gáy nằm trên bàn, khăn tay tiền mở ra bên cạnh. Sau đêm trăng, Huyền và Lưu bàn chuyện trốn như người lớn thật sự. Lưu viết thư vào Nam Kỳ xin một chân dạy học, chờ hồi âm. [softly] Huyền đếm tiền dành dụm, tính vé tàu, phòng thuê, những thứ rất nhỏ mà hai người trẻ tưởng đủ để bắt đầu một đời khác.
```

**`T133.01`** (`HUYỀN` · nghỉ 0,55 s · `[warmly]` · ghi chú gốc: *Thực tế, quyết*) -> `voice/locked-2026-12-27/HUYEN/T133.01_HUYEN_4d037b8a4c12.wav`
```text
[warmly] Em đếm rồi. Đủ hai vé tàu vào Nam, thuê một gian phòng nhỏ, ăn được một tháng. Anh dạy học, em may vá. Mình sống được.
```

**`T133.02`** (`LƯU` · nghỉ 0,45 s · `[curious, wryly]` · ghi chú gốc: *Lo, thật*) -> `voice/locked-2026-12-27/LUU/T133.02_LUU_2a554fb3139d.wav`
```text
[curious, wryly] Em ăn một tháng, hay cả hai đứa ăn một tháng?
```

**`T133.03`** (`HUYỀN` · nghỉ 0,55 s · `[warmly]` · ghi chú gốc: *Hóm, thách thức*) -> `voice/locked-2026-12-27/HUYEN/T133.03_HUYEN_9141d48f36e1.wav`
```text
[warmly] Cả hai, nếu anh ăn ít… Anh mà hối hận vì đói, em bỏ anh ở ga luôn đấy.
```

**`T133.04`** (`NGƯỜI DẪN` · nghỉ 0,55 s · ghi chú gốc: *Chờ đợi, montage*) -> `voice/locked-2026-12-27/NGUOI_DAN/T133.04_NGUOI_DAN_2b3f70c8c683.wav`
```text
Rồi hai người chờ. Hộp thư ngoài cổng mở ra đóng vào, Huyền nhìn cổng đến mỏi mắt, Lưu lật sách mà chữ không vào đầu.
```

**`T133.05`** (`NGƯỜI DẪN` · nghỉ 0,55 s · ghi chú gốc: *Chờ thư Nam Kỳ*) -> `voice/locked-2026-12-27/NGUOI_DAN/T133.05_NGUOI_DAN_e767969a1344.wav`
```text
Chờ thư Nam Kỳ, chờ một chỗ dạy học, chờ một lối thoát không phải quỳ xin cha mẹ.
```

**`T134.901`** (`NGƯỜI DẪN` · nghỉ 0,65 s · ghi chú gốc: *CH-9 tả cảnh*) -> `voice/locked-2026-12-27/NGUOI_DAN/T134.901_NGUOI_DAN_c53d5200f4e9.wav`
```text
Bữa cơm tối cả nhà quây quanh mâm. Mẹ cúi mặt. Bà hai phe quạt. Ngoài hành lang, Lưu ôm sách đứng nghe.
```

**`T134`** (`HUYỀN` · nghỉ 0,45 s · `[guarded]` · ghi chú gốc: *Thẳng, thách thức*) -> `voice/locked-2026-12-27/HUYEN/T134_HUYEN_bfb2ccc1f80a.wav`
```text
[guarded] Con không lấy cậu Kim.
```

**`T135`** (`CHA HUYỀN` · nghỉ 0,45 s · `[icy]` · ghi chú gốc: *Giận*) -> `voice/locked-2026-12-27/CHA_HUYEN/T135_CHA_HUYEN_bf9bbfa956fa.wav`
```text
[icy] Mày nói lại xem?
```

**`T136`** (`HUYỀN` · nghỉ 0,55 s · `[guarded]` · ghi chú gốc: *Đối đáp*) -> `voice/locked-2026-12-27/HUYEN/T136_HUYEN_c60cf4c8d3c1.wav`
```text
[guarded] Con không thương cậu ấy. Cha chưa hỏi con một câu nào, sao cha đã nhận lời người ta?
```

**`T137`** (`CHA HUYỀN` · nghỉ 0,65 s · `[stern]` · ghi chú gốc: *Thể thống*) -> `voice/locked-2026-12-27/CHA_HUYEN/T137_CHA_HUYEN_d7e70987384d.wav`
```text
[stern] Con gái nhà này không cần thương trước. Lấy chồng rồi khắc thương. Nhà cậu Kim là tham tá, có ô tô, có của ăn của để. Mày định làm mất thể thống nhà này đến bao giờ?
```

**`T137.01`** (`NGƯỜI DẪN` · nghỉ 0,55 s · ghi chú gốc: *Giải thích tham tá*) -> `voice/locked-2026-12-27/NGUOI_DAN/T137.01_NGUOI_DAN_1c3aec6a2675.wav`
```text
Tham tá thời Pháp thuộc là công chức hành chính hạng trung, kiểu chuyên viên nhà nước thời nay, lương cao, có ô tô, có tiếng nói.
```

**`T137.02`** (`NGƯỜI DẪN` · nghỉ 0,55 s · `[dryly]` · ghi chú gốc: *Xi-vi biết đi*) -> `voice/locked-2026-12-27/NGUOI_DAN/T137.02_NGUOI_DAN_30598392e66e.wav`
```text
[dryly] Trong mắt ông phán, Kim là một cái xi-vi biết đi: chức vụ, nhà giàu, xe riêng, răng vàng.
```

**`T137.03`** (`NGƯỜI DẪN` · nghỉ 0,55 s · `[wryly] → [dryly]` · ghi chú gốc: *Trào phúng*) -> `voice/locked-2026-12-27/NGUOI_DAN/T137.03_NGUOI_DAN_7e3244243625.wav`
```text
[wryly] Thời nay gọi là xem xi-vi rồi chốt luôn, không cần phỏng vấn. [dryly] Thời ấy còn tệ hơn, xi-vi này do cha duyệt.
```

**`T137.04`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[chuckles]` · ghi chú gốc: *Punchline Tinder*) -> `voice/locked-2026-12-27/NGUOI_DAN/T137.04_NGUOI_DAN_8fa6dad3c3e2.wav`
```text
[chuckles] May là ngày đó không có Tin-đơ, chứ không là ông phán lướt Tin-đơ thay con gái.
```

**`T138.901`** (`NGƯỜI DẪN` · nghỉ 0,65 s · ghi chú gốc: *CH-9 tả cảnh*) -> `voice/locked-2026-12-27/NGUOI_DAN/T138.901_NGUOI_DAN_a0daf8cef3cb.wav`
```text
Huyền cầu cứu mẹ. Mẹ cúi xuống chén cơm, tránh ánh mắt con gái.
```

**`T138`** (`BÀ HAI` · nghỉ 0,65 s · `[smooth] → [smug]` · ghi chú gốc: *Châm, đời*) -> `voice/locked-2026-12-27/BA_HAI/T138_BA_HAI_df7f1c1b6192.wav`
```text
[smooth] Chị cả nói với cháu đi. Con gái lớn rồi, kén chọn quá người ta lại bảo nhà mình không biết dạy. [smug] Cậu Kim giàu thế, bao nhiêu nhà muốn gả con mà không được.
```

**`T139`** (`HUYỀN` · nghỉ 0,65 s · `[clipped] → [steady]` · ghi chú gốc: *Sắc, thách thức*) -> `voice/locked-2026-12-27/HUYEN/T139_HUYEN_b15611734d68.wav`
```text
[clipped] Thế sao dì không gả cho cậu ấy? Dì thích ô tô, thích nhà giàu, dì lấy đi. [steady] Con chỉ xin cha mẹ hỏi con một câu thôi: con có muốn không?
```

**`T140.901`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[urgent]` · ghi chú gốc: *CH-9 tả cảnh*) -> `voice/locked-2026-12-27/NGUOI_DAN/T140.901_NGUOI_DAN_f33b6e6d4680.wav`
```text
[urgent] Cha đập bàn. Mẹ nắm lấy tay áo Huyền. Lưu bước tới một bước… rồi dừng lại.
```

**`T140`** (`CHA HUYỀN` · nghỉ 0,65 s · `[stern]` · ghi chú gốc: *Quát, nhốt*) -> `voice/locked-2026-12-27/CHA_HUYEN/T140_CHA_HUYEN_8bb42832b18e.wav`
```text
[stern] Láo! Từ hôm nay mày ở trong phòng, không ra phố, không tiếp khách, không đọc sách vớ vẩn nữa. Cuối tháng này cưới. Ai còn dung túng cho nó, đừng trách tao.
```

**`T141`** (`NGƯỜI DẪN` · nghỉ 0,65 s · ghi chú gốc: *Lưu biến mất*) -> `voice/locked-2026-12-27/NGUOI_DAN/T141_NGUOI_DAN_6724d1ff4d6d.wav`
```text
Từ hôm ấy, Lưu ít về nhà ăn cơm, nhiều đêm không ngủ ở phòng học nữa. Huyền muốn hỏi anh đi đâu, lại sợ hỏi nhiều người ta sinh nghi. Cô chỉ nhìn ghế trống bên bàn sách, ruột gan càng lúc càng nóng như lửa đốt.
```

**`T142`** (`HUYỀN` · nghỉ 0,55 s · `[hesitant]` · ghi chú gốc: *Khẽ, lo*) -> `voice/locked-2026-12-27/HUYEN/T142_HUYEN_604b1c7daaec.wav`
```text
[hesitant] Anh Lưu mấy hôm nay không về ăn cơm. Cha mẹ có biết anh đi đâu không?
```

**`T142.01`** (`CHA HUYỀN` · nghỉ 0,55 s · `[clipped]` · ghi chú gốc: *Lạnh, gạt*) -> `voice/locked-2026-12-27/CHA_HUYEN/T142.01_CHA_HUYEN_877200bf708d.wav`
```text
[clipped] Nó lớn rồi, đi đâu thì đi. Mày lo chuyện cưới của mày đi, đừng lo chuyện thiên hạ.
```

**`T142.02`** (`NGƯỜI DẪN` · nghỉ 0,65 s · ghi chú gốc: *Đóng câu hỏi*) -> `voice/locked-2026-12-27/NGUOI_DAN/T142.02_NGUOI_DAN_f8f83ef44ab6.wav`
```text
Huyền im lặng. Cô không dám hỏi nữa, vì hỏi thêm một câu, người ta sẽ biết cô đang chờ ai.
```

**`T143`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[sober] → [thoughtful]` · ghi chú gốc: *Bình, sắc*) -> `voice/locked-2026-12-27/NGUOI_DAN/T143_NGUOI_DAN_c16de779d899.wav`
```text
[sober] Người trẻ phản kháng thường không bắt đầu bằng một bài diễn văn. Nó bắt đầu bằng một câu rất nhỏ: “Con không muốn.” [thoughtful] Nhưng trong nhà ông phán, câu ấy nặng hơn cả việc mất thể thống. Vì nếu Huyền được quyền không muốn lấy Kim, mẹ cô cũng sẽ phải tự hỏi vì sao cả đời mình chưa từng được quyền không muốn điều gì.
```

**`T144`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[measured]` · ghi chú gốc: *Montage, bế tắc*) -> `voice/locked-2026-12-27/NGUOI_DAN/T144_NGUOI_DAN_e4688fcc9bfb.wav`
```text
[measured] Những ngày sau đó, sân nhà ông phán đầy sính lễ, phòng khách trải vải gấm, thợ may ra vào, họ hàng xì xào. Nhà ông phán chuẩn bị cưới như chuẩn bị một lễ hội. Huyền bị giữ trong phòng, ngày nào cũng nhìn ra cổng, chờ một lá thư, chờ một người, chờ một tin tức đủ làm đám cưới dừng lại.
```

**`T145`** (`LƯU` · nghỉ 0,55 s · `[weary]` · ghi chú gốc: *Khẽ, trấn an*) -> `voice/locked-2026-12-27/LUU/T145_LUU_c24fb7e556b1.wav`
```text
[weary] Huyền cứ yên tâm. Còn hai tuần nữa. Anh xin khất ít ngày, đừng rối trí.
```

**`T146`** (`NGƯỜI DẪN` · nghỉ 0,65 s · ghi chú gốc: *Lo, montage*) -> `voice/locked-2026-12-27/NGUOI_DAN/T146_NGUOI_DAN_56004ade90db.wav`
```text
Huyền cố yên tâm trông cậy nơi Lưu. Cô không biết lời trấn an ấy là để dỗ cô, hay để Lưu tự dỗ chính mình.
```

**`T147`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[low, steady]` · ghi chú gốc: *Bí ẩn, chậm*) -> `voice/locked-2026-12-27/NGUOI_DAN/T147_NGUOI_DAN_e71abc37520a.wav`
```text
[low, steady] Rồi một buổi sáng, ghế của Lưu bên bàn cơm trống. Buổi tối, phòng học cũng trống. Huyền hỏi, cha chỉ gạt đi. Cô không dám hỏi nữa, chỉ nghe tiếng thợ may, tiếng họ hàng, tiếng chuẩn bị cưới mỗi ngày một gần, còn người mình chờ thì không thấy đâu.
```

**`T147.01.901`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[low tone]` · ghi chú gốc: *CH-9 tả cảnh*) -> `voice/locked-2026-12-27/NGUOI_DAN/T147.01.901_NGUOI_DAN_afe854c86427.wav`
```text
[low tone] Đêm ấy Lưu ngồi một mình. Thư Nam Kỳ vẫn chưa đến. Sách mở trước mặt mà không đọc nổi một chữ… anh ôm đầu.
```

**`T147.01`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[quietly]` · ghi chú gốc: *Tâm lý Lưu*) -> `voice/locked-2026-12-27/NGUOI_DAN/T147.01_NGUOI_DAN_7e3b9759e48b.wav`
```text
[quietly] Huyền không biết Lưu đang ở đâu. Cô chỉ biết mỗi ngày trôi qua, áo cưới gần xong hơn, sính lễ đầy sân hơn, còn lời hứa của Lưu mỏng dần như sợi chỉ. Ban ngày cô tự nhủ còn hai tuần, còn thư Nam Kỳ, còn cách. Ban đêm, nghe tiếng họ hàng bàn chuyện cưới dưới nhà, cô nằm im, ruột gan nóng như lửa đốt, sợ nhất là sáng mai thức dậy vẫn không thấy anh.
```

**`T148`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[low tone]` · ghi chú gốc: *Không lãng mạn hóa*) -> `voice/locked-2026-12-27/NGUOI_DAN/T148_NGUOI_DAN_ac96d0d09b1b.wav`
```text
[low tone] Sáng hôm ấy, nhà ông phán bỗng yên lạ. Không tiếng thợ may, không tiếng họ hàng cười nói. Mẹ Huyền đi qua sân rất chậm, tay nắm chặt mép áo. Huyền nhìn qua khe cửa, tim đập thình thịch, linh cảm có chuyện không lành mà không dám gọi mẹ hỏi.
```

**`T148.01`** (`NGƯỜI DẪN` · nghỉ 0,55 s · ghi chú gốc: *Chuyển cảnh*) -> `voice/locked-2026-12-27/NGUOI_DAN/T148.01_NGUOI_DAN_c13ee4a1d1c1.wav`
```text
Mẹ dừng trước cửa phòng Huyền rất lâu.
```

**`T148.02`** (`NGƯỜI DẪN` · nghỉ 0,55 s · ghi chú gốc: *Nín thở*) -> `voice/locked-2026-12-27/NGUOI_DAN/T148.02_NGUOI_DAN_b11413fa13bc.wav`
```text
Huyền đứng sau cánh cửa cài then, không dám thở mạnh.
```

**`T148.03`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[low tone]` · ghi chú gốc: *Mẹ gọi*) -> `voice/locked-2026-12-27/NGUOI_DAN/T148.03_NGUOI_DAN_ca032bb55f96.wav`
```text
[low tone] Rồi mẹ khẽ gọi, giọng như sợ chính mình nghe thấy.
```

**`T149`** (`MẸ HUYỀN` · nghỉ 0,65 s · `[low tone]` · ghi chú gốc: *Đau, muộn*) -> `voice/locked-2026-12-27/ME_HUYEN/T149_ME_HUYEN_48a6bff4d29c.wav`
```text
[low tone] Huyền… cậu Lưu… đi rồi.
```

**`T150`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[flatly]` · ghi chú gốc: *Không khóc ngay*) -> `voice/locked-2026-12-27/NGUOI_DAN/T150_NGUOI_DAN_9f2bcb152adc.wav`
```text
[flatly] Mẹ nói xong… Huyền không khóc ngay.
```

**`T150.001`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[hollow]` · ghi chú gốc: *Đứng yên*) -> `voice/locked-2026-12-27/NGUOI_DAN/T150.001_NGUOI_DAN_4d7d7769b6cd.wav`
```text
[hollow] Cô đứng yên, mắt nhìn vào khoảng trống trước mặt, như người vừa nghe một câu không thuộc về đời mình.
```

**`T150.002`** (`NGƯỜI DẪN` · nghỉ 0,65 s · ghi chú gốc: *Nhớ*) -> `voice/locked-2026-12-27/NGUOI_DAN/T150.002_NGUOI_DAN_d20143df7b55.wav`
```text
Rồi cô chợt nhớ tiếng Lưu dặn đừng rối trí, nhớ bàn tay anh nắm tay cô đêm trăng, nhớ lời hứa còn hai tuần nữa.
```

**`T150.003`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[hollow]` · ghi chú gốc: *Gần*) -> `voice/locked-2026-12-27/NGUOI_DAN/T150.003_NGUOI_DAN_7e83cac31739.wav`
```text
[hollow] Những thứ ấy còn rất gần… gần đến mức cô không hiểu sao người vừa hứa lại không còn nữa.
```

**`T150.004`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[low tone]` · ghi chú gốc: *Ngồi thụp*) -> `voice/locked-2026-12-27/NGUOI_DAN/T150.004_NGUOI_DAN_1ccc340847be.wav`
```text
[low tone] Huyền ôm ngực, ngồi thụp xuống sau cánh cửa, cắn chặt môi để không bật thành tiếng.
```

**`T150.005`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[hollow]` · ghi chú gốc: *Đám tang*) -> `voice/locked-2026-12-27/NGUOI_DAN/T150.005_NGUOI_DAN_68966be88995.wav`
```text
[hollow] Ngoài sân, sính lễ vẫn đỏ… Trong phòng, một đám tang không ai dám gọi tên vừa bắt đầu.
```

**`T150.01`** (`NGƯỜI DẪN` · nghỉ 0,65 s · ghi chú gốc: *Muốn hỏi*) -> `voice/locked-2026-12-27/NGUOI_DAN/T150.01_NGUOI_DAN_d712bb5f6133.wav`
```text
Cô muốn hỏi mẹ, anh ra đi thế nào, ở đâu, có ai bên cạnh không, có để lại lời gì cho cô không.
```

**`T150.011`** (`NGƯỜI DẪN` · nghỉ 0,65 s · ghi chú gốc: *Khép lại*) -> `voice/locked-2026-12-27/NGUOI_DAN/T150.011_NGUOI_DAN_ffef010c5b01.wav`
```text
Nhưng miệng mở ra… rồi lại khép lại.
```

**`T150.012`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[flatly]` · ghi chú gốc: *Cô dâu*) -> `voice/locked-2026-12-27/NGUOI_DAN/T150.012_NGUOI_DAN_9c8ba343e300.wav`
```text
[flatly] Trong căn nhà này, cô là cô dâu sắp cưới Kim, không phải người được khóc cho Lưu.
```

**`T150.013`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[weary]` · ghi chú gốc: *Chia hai*) -> `voice/locked-2026-12-27/NGUOI_DAN/T150.013_NGUOI_DAN_58dd575eaf90.wav`
```text
[weary] Huyền chỉ biết ôm gối, nghe tiếng chuẩn bị cưới ngoài sân, cảm giác như đời mình bị chia làm hai: một nửa đang mặc áo cưới, một nửa vừa chôn người mình thương mà không được thắp một nén nhang.
```

**`T150.02`** (`NGƯỜI DẪN` · nghỉ 0,55 s · ghi chú gốc: *Kỷ niệm*) -> `voice/locked-2026-12-27/NGUOI_DAN/T150.02_NGUOI_DAN_38fdf9fd9285.wav`
```text
Rồi kỷ niệm ùa về không theo thứ tự nào.
```

**`T150.021`** (`NGƯỜI DẪN` · nghỉ 0,55 s · `[gentle, reflective]` · ghi chú gốc: *Thư*) -> `voice/locked-2026-12-27/NGUOI_DAN/T150.021_NGUOI_DAN_98efd8cb9fb2.wav`
```text
[gentle, reflective] Lá thư trong hộp lược. Lưu khóc nói oán Tạo hóa sinh ra có họ.
```

**`T150.022`** (`NGƯỜI DẪN` · nghỉ 0,55 s · `[gentle, reflective]` · ghi chú gốc: *Đêm trăng*) -> `voice/locked-2026-12-27/NGUOI_DAN/T150.022_NGUOI_DAN_7e28f6b4a30e.wav`
```text
[gentle, reflective] Đêm trăng anh nắm tay cô, vụng về mà thật lòng.
```

**`T150.023`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[gentle, reflective]` · ghi chú gốc: *Đếm tiền*) -> `voice/locked-2026-12-27/NGUOI_DAN/T150.023_NGUOI_DAN_1ce896c8a19a.wav`
```text
[gentle, reflective] Buổi sáng hai người đếm tiền trong khăn tay, tính vé tàu vào Nam, cười vì chuyện ăn ít ăn nhiều.
```

**`T150.024`** (`NGƯỜI DẪN` · nghỉ 0,65 s · ghi chú gốc: *Tương lai*) -> `voice/locked-2026-12-27/NGUOI_DAN/T150.024_NGUOI_DAN_d8c231ea4674.wav`
```text
Mới hôm qua thôi, tương lai còn là một căn phòng nhỏ, một chỗ dạy học, một đời sống nghèo mà có nhau.
```

**`T150.025`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[flatly] → [hollow]` · ghi chú gốc: *Âm dương*) -> `voice/locked-2026-12-27/NGUOI_DAN/T150.025_NGUOI_DAN_4f4fce3c23f2.wav`
```text
[flatly] Hôm nay, người ở lại bước lên xe hoa, người ra đi nằm dưới đất lạnh. [hollow] Âm dương cách biệt… vậy mà tiếng Lưu dặn đừng rối trí vẫn còn vang bên tai cô.
```

**`T151`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[sober]` · ghi chú gốc: *Phòng khách*) -> `voice/locked-2026-12-27/NGUOI_DAN/T151_NGUOI_DAN_6f85d449d85a.wav`
```text
[sober] Trong phòng khách, hoa cưới chất đầy bàn, mùi ngọt đến ngạt, thợ may trải gấm đỏ rượu đo áo cưới, kéo cắt đều đều như không ai vừa ra đi.
```

**`T151.01`** (`NGƯỜI DẪN` · nghỉ 0,65 s · ghi chú gốc: *Mắt sưng*) -> `voice/locked-2026-12-27/NGUOI_DAN/T151.01_NGUOI_DAN_7deaa3ffc911.wav`
```text
Huyền mắt sưng không còn khóc, như ngồi giữa đám tang không ai thừa nhận.
```

**`T151.02`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[flatly] → [icy]` · ghi chú gốc: *Đo áo*) -> `voice/locked-2026-12-27/NGUOI_DAN/T151.02_NGUOI_DAN_cab1adfdf0aa.wav`
```text
[flatly] Người ta đo áo cho cô, không ai đo nỗi đau của cô. [icy] Lễ giáo chỉ cần cô ngoan… không cần cô sống.
```

**`T152`** (`CHA HUYỀN` · nghỉ 0,65 s · `[stern]` · ghi chú gốc: *Không biết, thể thống*) -> `voice/locked-2026-12-27/CHA_HUYEN/T152_CHA_HUYEN_56662395c42c.wav`
```text
[stern] Sao mắt sưng thế kia? Sắp cưới rồi, đừng để nhà người ta nhìn vào lại cười cho. Chuẩn bị đi, đừng làm mất thể thống.
```

**`T152.01`** (`NGƯỜI DẪN` · nghỉ 0,55 s · ghi chú gốc: *Cha không biết*) -> `voice/locked-2026-12-27/NGUOI_DAN/T152.01_NGUOI_DAN_196363d64ed4.wav`
```text
Cha không biết vì sao con gái khóc.
```

**`T152.02`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[flatly]` · ghi chú gốc: *Xấu mặt*) -> `voice/locked-2026-12-27/NGUOI_DAN/T152.02_NGUOI_DAN_f317376e1e75.wav`
```text
[flatly] Ông chỉ thấy mắt sưng làm xấu mặt nhà ông trước ngày cưới.
```

**`T152.03`** (`NGƯỜI DẪN` · nghỉ 0,75 s · ghi chú gốc: *Cúi đầu*) -> `voice/locked-2026-12-27/NGUOI_DAN/T152.03_NGUOI_DAN_c5e562a98d6a.wav`
```text
Huyền cúi đầu, không giải thích. Giải thích cũng không ai tin một cô dâu sắp cưới lại đang để tang người khác trong lòng.
```

**`T153`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[low, steady] → [flatly]` · ghi chú gốc: *Ba hôm sau*) -> `voice/locked-2026-12-27/NGUOI_DAN/T153_NGUOI_DAN_3f2a798a683e.wav`
```text
[low, steady] Ba hôm sau, đám cưới cậu Kim vẫn đến đúng hẹn, đủ sính lễ, đủ thể thống… [flatly] chỉ thiếu một điều: cô dâu có muốn lấy chồng không.
```

**`T153.01`** (`NGƯỜI DẪN` · nghỉ 0,55 s · `[hollow]` · ghi chú gốc: *Không khóc*) -> `voice/locked-2026-12-27/NGUOI_DAN/T153.01_NGUOI_DAN_847693545559.wav`
```text
[hollow] Huyền không khóc nữa.
```

**`T153.02`** (`NGƯỜI DẪN` · nghỉ 0,75 s · ghi chú gốc: *Xe hoa*) -> `voice/locked-2026-12-27/NGUOI_DAN/T153.02_NGUOI_DAN_9241cc9b61a2.wav`
```text
Cô bước lên xe hoa với một lời hứa đã chết, một lá thư không bao giờ đến, và một câu hỏi không ai trong nhà dám hỏi: nếu Lưu còn sống… thì hôm nay Huyền sẽ ở đâu?
```

**`T153.03`** (`NGƯỜI DẪN` · nghỉ 1,20 s · `[low, steady]` · ghi chú gốc: *Im lặng*) -> `voice/locked-2026-12-27/NGUOI_DAN/T153.03_NGUOI_DAN_6f6e917c5058.wav`
```text
[low, steady] Im lặng của cô đáng sợ hơn tiếng khóc, vì trong im lặng ấy, có một điều gì đó vừa đổi khác. Chưa ai biết… kể cả Huyền.
```

### `SC-09` — Cô dâu để tang · `T153.902–T181.03`
**Cổng ngữ cảnh 5 lớp (`voice-director`):**
- *1. Không gian & mic:* Xe hoa/sảnh tiệc ồn ào (`brisk`, `BGM-43`) → phòng tân hôn đóng kín cửa về đêm (gần mic, trầm lạnh, tiếng ngáy xa).
- *2. Thể loại / Safe zone:* Châm biếm đen nhắm vào lễ cưới phô trương/ông phán/Kim (`T158.01`, `T161`, `T177–T177.06`); cấm cười trên cô dâu Huyền.
- *3. Tâm lý, muốn/giấu & arc:* Huyền trống rỗng sau cái chết của Lưu (`T155`, `T157`, `T171.01`); Kim tự mãn trơ trẽn khoe bệnh phong tình như đức tính (`T176`).
- *4. POV / trích lời trực tiếp:* Người kể đổi nhịp linh hoạt từ satire (`showroom`, `dự án ma`, `plót tuýt`) sang giọng phẳng buồn đêm tân hôn (`T179–T179.05`).
- *5. Bàn giao `06`/`06b` & `stability`:* `BGM-43` *worldized* LPF sau cửa phòng tân hôn; pháo cưới `SFX-114`, ngáy `SFX-148`, đồng hồ `SFX-32`; target `stability=0.48` (`T177=0.42`, `T179.04=0.42`).
- **Diễn xuất:** Đối lập giữa bề mặt rộn ràng (pháo, khách, Kim tự mãn) và giọng kể tỉnh bơ chua chát. *(Cấm lặp: Không cười vào Huyền cô dâu; hài chỉ chĩa vào lễ cưới phô trương và thói duyệt *profile* của ông phán.)*
- **Âm thanh / nhịp cảnh:** Pháo nổ, tiệc cưới diegetic `BGM-43`, ly tách, chuyển sang room tone lạnh đêm tân hôn, còi ô tô.

**`T153.902`** (`NGƯỜI DẪN` · nghỉ 0,85 s · ghi chú gốc: *Chuyển cảnh văn học*) -> `voice/locked-2026-12-27/NGUOI_DAN/T153.902_NGUOI_DAN_ba58da5098a1.wav`
```text
Rồi pháo nổ. Khách cười nói. Xe hoa dừng trước nhà Kim, và đời Huyền rẽ sang một con phố khác.
```

**`T154.901`** (`NGƯỜI DẪN` · nghỉ 0,65 s · ghi chú gốc: *CH-9 tả cảnh*) -> `voice/locked-2026-12-27/NGUOI_DAN/T154.901_NGUOI_DAN_27131ff7599b.wav`
```text
Xe hoa đến nhà Kim giữa bao nhiêu khách khứa. Kim nắm lấy cổ tay Huyền.
```

**`T154`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[steady] → [hollow]` · ghi chú gốc: *Chuyển cảnh*) -> `voice/locked-2026-12-27/NGUOI_DAN/T154_NGUOI_DAN_b53651342b50.wav`
```text
[steady] Ngày cưới, Huyền bước lên xe hoa. Ngoài mặt là cô dâu nhà ông phán gả cho cậu Kim tham tá. [hollow] Trong lòng, cô vẫn để tang một người không ai trong tiệc cưới dám nhắc tên.
```

**`T155`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[flatly]` · ghi chú gốc: *Để tang*) -> `voice/locked-2026-12-27/NGUOI_DAN/T155_NGUOI_DAN_10db22a67a41.wav`
```text
[flatly] Cô không khóc nữa. Nước mắt đã khô sau cánh cửa cài then. Chỉ còn im lặng…
```

**`T156`** (`KIM` · nghỉ 0,45 s · `[smug]` · ghi chú gốc: *Nhắc cười*) -> `voice/locked-2026-12-27/KIM/T156_KIM_75c87a9bd90d.wav`
```text
[smug] Em cười lên. Người ta đang nhìn vợ anh đấy.
```

**`T157`** (`HUYỀN` · nghỉ 0,45 s · ghi chú gốc: *Sắc, lạnh*) -> `voice/locked-2026-12-27/HUYEN/T157_HUYEN_b1ae6fe9ab26.wav`
```text
Em cười rồi đấy. Anh xem có vừa ý khách không?
```

**`T158`** (`NGƯỜI DẪN` · nghỉ 0,65 s · ghi chú gốc: *Tiệc cưới*) -> `voice/locked-2026-12-27/NGUOI_DAN/T158_NGUOI_DAN_9ed57767cdc8.wav`
```text
Đám cưới đủ pháo, trống chiêng, ô tô và khách khứa.
```

**`T158.01`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[dryly]` · ghi chú gốc: *Showroom*) -> `voice/locked-2026-12-27/NGUOI_DAN/T158.01_NGUOI_DAN_0227c2b93f08.wav`
```text
[dryly] Chú rể đứng cạnh cô dâu như chủ sô-rum đứng cạnh sản phẩm đắt tiền, chờ thiên hạ khen mình chọn hàng khéo.
```

**`T158.02`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[measured]` · ghi chú gốc: *Đẹp*) -> `voice/locked-2026-12-27/NGUOI_DAN/T158.02_NGUOI_DAN_1eaf44e36baa.wav`
```text
[measured] Huyền áo gấm đỏ rượu ôm eo, tóc đen dài xõa xuống lưng, cổ trắng, mắt ướt mà nhìn thẳng không né ai. Cô đẹp kiểu mong manh khiến đàn ông muốn che chở, lại kiêu đến mức ai cũng muốn chinh phục. Cả phòng ngoái nhìn, còn cô chỉ cười nhẹ như biết rõ mình đang làm họ mất tập trung.
```

**`T158.03`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[flatly]` · ghi chú gốc: *Nhiệm vụ*) -> `voice/locked-2026-12-27/NGUOI_DAN/T158.03_NGUOI_DAN_bf41b6224496.wav`
```text
[flatly] Cô ngồi ở vị trí đẹp nhất tiệc cưới… nhiệm vụ duy nhất là không tự ý lên tiếng.
```

**`T159`** (`KHÁCH` · nghỉ 0,65 s · `[confident]` · ghi chú gốc: *Khen*) -> `voice/locked-2026-12-27/KHACH/T159_KHACH_93ddf2802fb4.wav`
```text
[confident] Đẹp đôi quá trời! Cô dâu xinh thế này, chú rể lại tham tá, có ô tô riêng nữa. Ông phán gả con vào chỗ tử tế rồi còn gì.
```

**`T160`** (`CHA HUYỀN` · nghỉ 0,65 s · `[smug]` · ghi chú gốc: *Tử tế*) -> `voice/locked-2026-12-27/CHA_HUYEN/T160_CHA_HUYEN_8e5cba11e145.wav`
```text
[smug] Nhà tôi gả con là phải chọn chỗ tử tế. Cậu Kim có chức, có xe, có nhà, sau này con Huyền chỉ việc hưởng phúc.
```

**`T161`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[sarcastic] → [dryly]` · ghi chú gốc: *Tử tế*) -> `voice/locked-2026-12-27/NGUOI_DAN/T161_NGUOI_DAN_48d010ea6c1f.wav`
```text
[sarcastic] “Tử tế” là gồm có chức, có xe, có nhà. Còn tính cách thì xét sau, và bảo hành hết hạn khi cưới xong. [dryly] Nếu nói theo kiểu Gen Dét bây giờ, thì hôn nhân này đúng kiểu dự án ma: brô-sua đẹp nhưng pháp lý mơ hồ, còn chủ đầu tư là cha cô dâu.
```

**`T161.01`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[dryly] → [flatly]` · ghi chú gốc: *Hồ sơ*) -> `voice/locked-2026-12-27/NGUOI_DAN/T161.01_NGUOI_DAN_e1b45b44b013.wav`
```text
[dryly] Cha Huyền duyệt hồ sơ của Kim như duyệt hồ sơ vay vốn: kiểm cả ô tô, kiểm cả răng vàng — [flatly] chỉ quên phỏng vấn con gái mình một câu: con có muốn không?
```

**`T171`** (`NGƯỜI DẪN` · nghỉ 0,65 s · ghi chú gốc: *Đêm tân hôn*) -> `voice/locked-2026-12-27/NGUOI_DAN/T171_NGUOI_DAN_c06f987f1882.wav`
```text
Đêm tân hôn, tiệc cưới ngoài phố đã tan, phòng ngủ nhà Kim chỉ còn tiếng đồng hồ và mùi rượu sót lại. Huyền ngồi trước gương, tháo từng món trang sức đặt xuống bàn, áo gấm đỏ rượu vẫn nặng trên vai, tóc đen dài xõa xuống lưng.
```

**`T171.01`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[hollow]` · ghi chú gốc: *Gương*) -> `voice/locked-2026-12-27/NGUOI_DAN/T171.01_NGUOI_DAN_7f41ca9c84af.wav`
```text
[hollow] Mặt trong gương vẫn đẹp, mắt vẫn sưng nhẹ. Cô nhìn mình như nhìn một người vừa được bàn giao sang nhà khác, kèm sính lễ và áo gấm.
```

**`T172`** (`KIM` · nghỉ 0,55 s · ghi chú gốc: *Say, lịch sự*) -> `voice/locked-2026-12-27/KIM/T172_KIM_93b534867dcb.wav`
```text
Em tháo trang sức đi, mệt cả ngày rồi. Anh ngồi đây thôi, không làm gì em đâu.
```

**`T173`** (`HUYỀN` · nghỉ 0,45 s · ghi chú gốc: *Ngạc nhiên*) -> `voice/locked-2026-12-27/HUYEN/T173_HUYEN_45ccf099f94d.wav`
```text
Anh nói thật à? Đêm tân hôn mà anh để em yên thế này sao?
```

**`T174`** (`KIM` · nghỉ 0,55 s · ghi chú gốc: *Cười gượng*) -> `voice/locked-2026-12-27/KIM/T174_KIM_4ee802ee3a2a.wav`
```text
Anh cũng muốn gần vợ lắm chứ. Nhưng bác sĩ dặn phải kiêng một thời gian.
```

**`T175`** (`HUYỀN` · nghỉ 0,45 s · ghi chú gốc: *Lo*) -> `voice/locked-2026-12-27/HUYEN/T175_HUYEN_aa1e7482ac2f.wav`
```text
Anh ốm à? Sao phải kiêng?
```

**`T176`** (`KIM` · nghỉ 0,65 s · `[smug] → [mischievously]` · ghi chú gốc: *Bệnh, tự hào*) -> `voice/locked-2026-12-27/KIM/T176_KIM_adedc6b5753e.wav`
```text
[smug] Anh đang chữa bệnh phong tình. Đàn ông bây giờ mắc bệnh ấy là chuyện thường, người ta còn năm lần bảy lượt. [mischievously] Anh mới lần đầu, thế là ngoan lắm rồi, mợ biết chưa?
```

**`T176.01`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[dryly]` · ghi chú gốc: *Châm biếm*) -> `voice/locked-2026-12-27/NGUOI_DAN/T176.01_NGUOI_DAN_0379a34d75cd.wav`
```text
[dryly] Huyền đứng sững trước gương. Kim nói rất tự hào, như vừa khoe một đức tính.
```

**`T177`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[chuckles]` · ghi chú gốc: *Plot twist*) -> `voice/locked-2026-12-27/NGUOI_DAN/T177_NGUOI_DAN_bf076d30cb8d.wav`
```text
[chuckles] Plót tuýt đêm tân hôn là đây.
```

**`T177.01`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[dryly] → [sarcastic]` · ghi chú gốc: *Profile*) -> `voice/locked-2026-12-27/NGUOI_DAN/T177.01_NGUOI_DAN_e23651f7f04f.wav`
```text
[dryly] Cha Huyền duyệt prô-fai Kim rất kỹ: tham tá, ô tô riêng, nhà riêng, răng vàng sáng bàn tiệc. [sarcastic] Nhưng ông chỉ quên duyệt mục sức khỏe của chú rể.
```

**`T177.02`** (`NGƯỜI DẪN` · nghỉ 0,55 s · `[chuckles]` · ghi chú gốc: *Xe sang*) -> `voice/locked-2026-12-27/NGUOI_DAN/T177.02_NGUOI_DAN_22f744bdd903.wav`
```text
[chuckles] Xe sang giấy tờ đẹp, nội thất bóng loáng.
```

**`T177.03`** (`NGƯỜI DẪN` · nghỉ 0,55 s · `[dryly]` · ghi chú gốc: *Niêm phong*) -> `voice/locked-2026-12-27/NGUOI_DAN/T177.03_NGUOI_DAN_aa746138109e.wav`
```text
[dryly] Nhưng máy niêm phong bảo trì, hãng dặn tạm không được lái.
```

**`T177.04`** (`NGƯỜI DẪN` · nghỉ 0,55 s · `[wryly]` · ghi chú gốc: *Ngoan*) -> `voice/locked-2026-12-27/NGUOI_DAN/T177.04_NGUOI_DAN_49d277556b8a.wav`
```text
[wryly] Kim còn tự hào mình ngoan vì bệnh phong tình mới lần đầu, chưa năm lần bảy lượt như thiên hạ.
```

**`T177.05`** (`NGƯỜI DẪN` · nghỉ 0,55 s · `[flatly]` · ghi chú gốc: *Cổ điển*) -> `voice/locked-2026-12-27/NGUOI_DAN/T177.05_NGUOI_DAN_918e3cecd9ae.wav`
```text
[flatly] Cổ điển, tôn trọng.
```

**`T177.06`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[chuckles]` · ghi chú gốc: *Tự tin*) -> `voice/locked-2026-12-27/NGUOI_DAN/T177.06_NGUOI_DAN_d4344ad2fbf2.wav`
```text
[chuckles] Tôn trọng ở đây là tôn trọng sự tự tin của anh.
```

**`T179.01`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[quietly]` · ghi chú gốc: *Đêm sau*) -> `voice/locked-2026-12-27/NGUOI_DAN/T179.01_NGUOI_DAN_b9645a6e0a95.wav`
```text
[quietly] Đêm sau, Kim ôm cô rất lâu, tay vuốt lưng, hơi thở nặng mùi rượu phả vào cổ.
```

**`T179.02`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[low tone]` · ghi chú gốc: *Khêu dậy*) -> `voice/locked-2026-12-27/NGUOI_DAN/T179.02_NGUOI_DAN_585e9550941c.wav`
```text
[low tone] Cơ thể Huyền nóng lên, tim đập nhanh, cô vừa sợ vừa chờ một điều gì đó trọn vẹn.
```

**`T179.03`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[flatly]` · ghi chú gốc: *Quay lưng*) -> `voice/locked-2026-12-27/NGUOI_DAN/T179.03_NGUOI_DAN_d4159ab200c7.wav`
```text
[flatly] Rồi Kim chợt nhớ bác sĩ dặn kiêng, buông cô ra, quay lưng đi ngáy.
```

**`T179.04`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[weary]` · ghi chú gốc: *Bóng tối*) -> `voice/locked-2026-12-27/NGUOI_DAN/T179.04_NGUOI_DAN_23b379c3648d.wav`
```text
[weary] Huyền nằm trong bóng tối, người còn run, lòng vừa ghê mùi rượu bệnh tật của chồng, vừa xấu hổ vì mình vẫn khao khát được ôm tiếp.
```

**`T179.05`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[thoughtful]` · ghi chú gốc: *Hỏi*) -> `voice/locked-2026-12-27/NGUOI_DAN/T179.05_NGUOI_DAN_f5164dcdced6.wav`
```text
[thoughtful] Lễ giáo dạy cô xấu hổ vì khao khát… Nhưng nằm nghe chồng ngáy, cô tự hỏi: nếu khao khát là hư, vì sao kẻ khêu dậy nó rồi bỏ mặc lại được gọi là chồng tử tế?
```

**`T181.001`** (`NGƯỜI DẪN` · nghỉ 0,65 s · ghi chú gốc: *Chuyển cảnh*) -> `voice/locked-2026-12-27/NGUOI_DAN/T181.001_NGUOI_DAN_57e44372e6df.wav`
```text
Sáng hôm sau, tiếng ly tiệc cưới còn leng keng dưới nhà, người hầu dọn bàn, còi ô tô Kim bóp ngoài cổng. Huyền áo dài ôm eo, tóc uốn sóng, đứng trước gương tập cười như tập một vai diễn.
```

**`T181.01`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[steady]` · ghi chú gốc: *KPI*) -> `voice/locked-2026-12-27/NGUOI_DAN/T181.01_NGUOI_DAN_ce887677facd.wav`
```text
[steady] Kim giao việc rất rõ: tối nay tiếp khách quan trọng, em mặc đẹp, cười nhiều, cho thiên hạ thấy vợ mình tân thời.
```

**`T181.02`** (`NGƯỜI DẪN` · nghỉ 0,65 s · ghi chú gốc: *Logo*) -> `voice/locked-2026-12-27/NGUOI_DAN/T181.02_NGUOI_DAN_4036264fdd01.wav`
```text
Huyền mới lấy chồng đã phải học vai phu nhân: cười đúng lúc, đẹp đúng chỗ, tiếp khách chu đáo để chồng nở mặt.
```

**`T181.025`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[brisk]` · ghi chú gốc: *Chuyển*) -> `voice/locked-2026-12-27/NGUOI_DAN/T181.025_NGUOI_DAN_ed14bbb71c56.wav`
```text
[brisk] Từ hôm ấy, Kim bắt đầu đưa Huyền đi khắp nơi: tiệc tùng, chợ phiên, trường đua, phòng trà. Đi đâu anh cũng giới thiệu vợ mình trước, cười rất hãnh diện.
```

**`T181.03`** (`NGƯỜI DẪN` · nghỉ 1,20 s · `[low, steady]` · ghi chú gốc: *Hook Tân*) -> `voice/locked-2026-12-27/NGUOI_DAN/T181.03_NGUOI_DAN_0450b0da4dc2.wav`
```text
[low, steady] Kim đem vợ đẹp đi tiếp khách, tưởng là khôn — Anh ta không biết mình vừa đưa mồi tới trước mặt bạn.
```

### `SC-10` — Tiếp đãi mặn mà hơn nữa · `T180.902–T211.02`
**Cổng ngữ cảnh 5 lớp (`voice-director`):**
- *1. Không gian & mic:* Trường đua nắng gió rộng (`T181.04–T185.03`) → phòng gương vắng chủ nhật (`T191–T194.01`, `hushed`) → bàn ăn tối (`T196–T200`) → bài thơ trào phúng.
- *2. Thể loại / Safe zone:* Châm biếm sắc nhắm vào thói *Âu hóa nửa mùa* của Kim (`T201.03–T201.24`, `T205.01` cờ đỏ); kín đáo cảnh gương `T191.01–T191.02`.
- *3. Tâm lý, muốn/giấu & arc:* Huyền bắt đầu khám phá sức hút bản thân (phản ứng trước đêm tân hôn bỏ mặc); Kim tự mãn mù quáng; Tân ngọt ngào tính toán.
- *4. POV / trích lời trực tiếp:* Người kể tung bài thơ 20 dòng `T201.05–T201.24` (neo nhịp đầu khổ tránh gắn tag máy móc từng dòng) rồi lạnh hẳn ở `T211.02`.
- *5. Bàn giao `06`/`06b` & `stability`:* `SFX-120` trường đua ngoài trời, `BGM-44` parlor, `SFX-106` ô tô cổ; target `stability=0.46` (`T182=0.42`, `T205.01=0.43`, `T211.02=0.52`).
- **Diễn xuất:** Nhịp đa tầng: tự mãn ở Kim, trơn tru lịch thiệp ở Tân, bình tĩnh quan sát ở người dẫn. *(Cấm lặp: Không diễn Tân như phản diện hoạt hình; sự nguy hiểm nằm ở giọng ngọt bình tĩnh.)*
- **Âm thanh / nhịp cảnh:** Trường đua/xe cổ, phòng khách parlor `BGM-44`, ly rượu, tiếng giày ngoài hiên, đồng hồ.

**`T180.902`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[measured]` · ghi chú gốc: *Chuyển cảnh văn học*) -> `voice/locked-2026-12-27/NGUOI_DAN/T180.902_NGUOI_DAN_afeeafd8301c.wav`
```text
[measured] Sáng hôm sau, ly tiệc cưới còn chưa dọn hết. Ngoài cổng, còi ô tô bóp một tiếng dài. Hà Nội chủ nhật đang chờ ngoài kia.
```

**`T181.04`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[conversational] → [dryly]` · ghi chú gốc: *Chuyển cảnh*) -> `voice/locked-2026-12-27/NGUOI_DAN/T181.04_NGUOI_DAN_249753b5e63b.wav`
```text
[conversational] Chiều chủ nhật, trường đua cá ngựa đông như hội, tiếng reo hò át cả tiếng còi ô tô ngoài cổng. Thiên hạ đến xem ngựa chạy. Kim vét xám cười toe, dắt Huyền áo dài ôm eo, tóc uốn sóng, son đỏ, đến để thiên hạ xem vợ mình. Thế mới gọi là văn minh. [dryly] Tuyệt đối điện ảnh, theo cách nói của đám trẻ bây giờ.
```

**`T181.05`** (`NGƯỜI DẪN` · nghỉ 0,65 s · ghi chú gốc: *Tân*) -> `voice/locked-2026-12-27/NGUOI_DAN/T181.05_NGUOI_DAN_0882f4b4f9eb.wav`
```text
Anh ta dừng trước một người đàn ông vét trắng, đứng cạnh chiếc ô tô bóng loáng. Người ấy nhàn nhã lạ thường, như cả Hà Nội này chỉ là sân chơi, còn việc đời thì để người khác lo hộ.
```

**`T182`** (`KIM` · nghỉ 0,65 s · `[smug] → [excited]`) -> `voice/locked-2026-12-27/KIM/T182_KIM_fc06e5e742a9.wav`
```text
[smug] Huyền, đây là anh Tân, bạn học cũ của anh. Con ông tổng đốc, du học Pháp về, ở Hà Nội có hai mươi nóc nhà cho thuê, chẳng phải làm việc cho Tây, chẳng bận vợ con. [excited] Văn minh lắm, sung sướng nhất đời đấy.
```

**`T182.01`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[dryly] → [chuckles]` · ghi chú gốc: *Giải thích*) -> `voice/locked-2026-12-27/NGUOI_DAN/T182.01_NGUOI_DAN_82b29d382483.wav`
```text
[dryly] Tổng đốc thời ấy là quan đầu một tỉnh lớn, quyền cả dân sự lẫn quân sự, con nhà ấy sinh ra đã ngồi chiếu trên. Người thường đi làm để nuôi nhà. Tân thì nhà nuôi người: hai mươi nóc cho thuê, tháng tháng tiền tự tìm đến, như lương hưu của một ông chưa từng đi làm ngày nào. [chuckles] Đời Tân, nói theo Gen Dét, peak từ lúc mới sinh ra.
```

**`T183`** (`TÂN` · nghỉ 0,65 s · `[smooth] → [warmly]`) -> `voice/locked-2026-12-27/TAN/T183_TAN_58a6336195d4.wav`
```text
[smooth] Anh Kim khen quá lời. Tôi chỉ là người không có việc gì làm, nên đành tự tìm việc vui. [warmly] Chị nhà hôm nay đẹp thế này, ngựa ngoài kia chạy nữa cũng chỉ tranh giải nhì thôi.
```

**`T183.01`** (`NGƯỜI DẪN` · nghỉ 0,65 s · ghi chú gốc: *Cơm nước gì chưa người đẹp*) -> `voice/locked-2026-12-27/NGUOI_DAN/T183.01_NGUOI_DAN_115be6425b2d.wav`
```text
Thời nay đám trẻ chào nhau bằng câu "cơm nước gì chưa người đẹp". Tân thời ấy lịch sự hơn, văn minh hơn, nhưng ý thì cũng chỉ có một: khen người đẹp để bắt chuyện.
```

**`T184`** (`HUYỀN` · nghỉ 0,45 s · `[mischievously]`) -> `voice/locked-2026-12-27/HUYEN/T184_HUYEN_6fbe11031ae5.wav`
```text
[mischievously] Anh Tân nói thế, chồng em lại tưởng anh khen con ngựa anh ấy vừa đặt tiền.
```

**`T184.01`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[measured] → [quietly]` · ghi chú gốc: *Ánh mắt*) -> `voice/locked-2026-12-27/NGUOI_DAN/T184.01_NGUOI_DAN_39ccfedc7854.wav`
```text
[measured] Kim cười lớn. Vỗ vai bạn. Tân cũng cười. Nhưng mắt hắn ở lại trên mặt Huyền… lâu hơn phép lịch sự cho phép. [quietly] Huyền biết. Cô không né.
```

**`T185`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[dryly]` · ghi chú gốc: *Nghe kỹ*) -> `voice/locked-2026-12-27/NGUOI_DAN/T185_NGUOI_DAN_2032751eea96.wav`
```text
[dryly] Kim giới thiệu Tân như khoe một chiếc ô tô đời mới. Gia thế có. Học thức có. Tiền bạc có. Tự do đủ đường. Nghe rất văn minh. Rất có tầm nhìn.
```

**`T185.01`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[thoughtful] → [wryly]` · ghi chú gốc: *Một mục*) -> `voice/locked-2026-12-27/NGUOI_DAN/T185.01_NGUOI_DAN_1aca8066d555.wav`
```text
[thoughtful] Huyền nghe đủ thứ. Nhưng chỉ nhớ một mục. Chẳng bận vợ con. Sống một mình. Hưởng lạc thú. Tự do đủ đường. [wryly] Bốn chữ cuối nghe như quảng cáo.
```

**`T185.02`** (`NGƯỜI DẪN` · nghỉ 0,75 s · ghi chú gốc: *Chưa đổi*) -> `voice/locked-2026-12-27/NGUOI_DAN/T185.02_NGUOI_DAN_db9468dfdc11.wav`
```text
Huyền cười. Đáp rất đúng phép. Chỉ có ánh mắt ấy ở lại trong đầu cô. Lâu hơn tiếng ngựa về đích. Lâu hơn cả phép lịch sự.
```

**`T185.03`** (`NGƯỜI DẪN` · nghỉ 0,75 s · ghi chú gốc: *Tóm*) -> `voice/locked-2026-12-27/NGUOI_DAN/T185.03_NGUOI_DAN_17f71194562e.wav`
```text
Tân lái xe đưa hai vợ chồng về, phóng nhanh đến mức Huyền vừa sợ vừa bật cười. Kim mời bạn vào nhà, sai vợ pha chè tiếp khách cho ra dáng phu nhân. Huyền đưa tách chè, tay hơi run. Tân nhận lấy, mắt vẫn không rời cô.
```

**`T188.02`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[quietly]` · ghi chú gốc: *Chuyển đêm*) -> `voice/locked-2026-12-27/NGUOI_DAN/T188.02_NGUOI_DAN_03afde7f38bb.wav`
```text
[quietly] Tối hôm ấy Tân về, nhà Kim lại yên như cũ. Chỉ có Huyền là không yên.
```

**`T188.03`** (`NGƯỜI DẪN` · nghỉ 0,65 s · ghi chú gốc: *Bữa cơm*) -> `voice/locked-2026-12-27/NGUOI_DAN/T188.03_NGUOI_DAN_d9ef40d68abf.wav`
```text
Trong bữa cơm, Kim kể Tân lấy vợ năm mười tám tuổi, đã bỏ vợ, sang Pháp rồi về vẫn sống một mình. Huyền nghe, không hỏi thêm, chỉ nhớ kỹ hai chữ tự do.
```

**`T189`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[quietly]` · ghi chú gốc: *Tưởng tượng*) -> `voice/locked-2026-12-27/NGUOI_DAN/T189_NGUOI_DAN_d426a2fbf87c.wav`
```text
[quietly] Đêm ấy Kim ôm vợ. Thắp lửa. Rồi quay lưng ngáy. Ngọn lửa ấy cháy một mình. Huyền nằm trong vòng tay chồng, mắt mở trong bóng tối. Trong đầu cô không phải tiếng ngáy của Kim. Là ánh mắt Tân ở trường đua. Là bàn tay Tân nhận tách chè. Chạm rất khẽ… mà nhớ rất lâu.
```

**`T189.01`** (`NGƯỜI DẪN` · nghỉ 0,65 s · ghi chú gốc: *Xấu hổ*) -> `voice/locked-2026-12-27/NGUOI_DAN/T189.01_NGUOI_DAN_38091a6f146f.wav`
```text
Cô tự hỏi, mình sao thế này. Chưa ai chạm vào ai. Chưa một lời hẹn hò. Vậy mà nằm cạnh chồng, cô đã nghĩ tới một người đàn ông khác. Cô xấu hổ. Nhưng xấu hổ không làm ánh mắt ấy biến mất. Nó chỉ làm cô nhớ kỹ hơn.
```

**`T189.02`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[softly] → [thoughtful] → [softly]` · ghi chú gốc: *Thừa nhận*) -> `voice/locked-2026-12-27/NGUOI_DAN/T189.02_NGUOI_DAN_3c935fa336ba.wav`
```text
[gentle, reflective] Điều làm cô sợ hơn là cảm giác ấy không biến mất khi cô tự mắng mình. Nó ở lại. Ấm. Và rõ. [thoughtful] Như lần đầu cô dám thừa nhận một điều. Cô không muốn làm ngọn lửa thắp lên rồi bỏ mặc nữa. Cô muốn có người ngồi lại bên lửa. Thêm củi. Che gió. Để ngọn lửa bừng lớn dần. Lớn đến đỉnh điểm. [softly] Rồi mới dịu xuống trong vòng tay người ấy.
```

**`T191`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[low tone]` · ghi chú gốc: *Chủ nhật*) -> `voice/locked-2026-12-27/NGUOI_DAN/T191_NGUOI_DAN_2b59865bf89a.wav`
```text
[low tone] Chủ nhật sau, Kim về quê. Nhà vắng hoe. Ngoài cổng, còi ô tô bóp một tiếng dài. Huyền mở tủ gương lấy áo dài. Tay cô dừng lại. Trong nhà yên lặng. Chỉ còn tiếng tim cô đập. Nhanh hơn tiếng còi xe.
```

**`T191.01`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[low tone]` · ghi chú gốc: *Tủ gương*) -> `voice/locked-2026-12-27/NGUOI_DAN/T191.01_NGUOI_DAN_8e4d0d277d50.wav`
```text
[low tone] Tiếng giày ngoài hiên. Rồi dừng yên. Trong gương, sau lưng Huyền… một bóng vét trắng. Tóc cô xõa xuống lưng. Áo cánh mỏng tang. Cô chưa quay lại.
```

**`T191.02`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[cool, poised] → [thoughtful]` · ghi chú gốc: *Dềnh dàng*) -> `voice/locked-2026-12-27/NGUOI_DAN/T191.02_NGUOI_DAN_aeff86e9b555.wav`
```text
[cool, poised] Huyền biết hắn đang nhìn. Cô không giật mình che chắn. Chỉ chậm rãi khoác áo dài lên vai. Dềnh dàng thêm vài giây… như cố tình để ánh mắt ấy cháy lâu hơn. [thoughtful] Trong gương, cô thấy mình vừa mong manh. Vừa nguy hiểm. Và lần đầu cô hiểu. Chỉ một ánh mắt của mình cũng đủ làm lòng Tân dậy sóng.
```

**`T191.03`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[low tone]` · ghi chú gốc: *Ngưỡng cửa*) -> `voice/locked-2026-12-27/NGUOI_DAN/T191.03_NGUOI_DAN_1797b7b05cc4.wav`
```text
[low tone] Tân vét trắng đứng sững ở ngưỡng cửa. Mũ cầm trong tay. Nắng chủ nhật rọi qua rèm. Hắn nuốt khan. Mắt không biết đặt vào đâu cho phải phép.
```

**`T192`** (`TÂN` · nghỉ 0,35 s · `[smooth]`) -> `voice/locked-2026-12-27/TAN/T192_TAN_50f11d93199c.wav`
```text
[smooth] Bẩm… thế ra anh Kim không có nhà?
```

**`T193`** (`HUYỀN` · nghỉ 0,45 s) -> `voice/locked-2026-12-27/HUYEN/T193_HUYEN_4f0d111f496d.wav`
```text
Vâng, nhà em có việc vội về quê, bảo em xin lỗi anh. Anh ngồi chơi xơi nước đã.
```

**`T194`** (`TÂN` · nghỉ 0,45 s · `[hesitant]`) -> `voice/locked-2026-12-27/TAN/T194_TAN_b2e484233655.wav`
```text
[hesitant] Thôi, chị cho phép… Tôi đi một mình vậy.
```

**`T194.01`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[quietly]` · ghi chú gốc: *Lùi cửa*) -> `voice/locked-2026-12-27/NGUOI_DAN/T194.01_NGUOI_DAN_c9f7b0eedabe.wav`
```text
[quietly] Tân lùi ra cửa. Mắt vẫn không rời Huyền. Cô khoác áo dài lên vai. Quay lại. Son đỏ. Mắt sáng. Như vừa thắng một ván cờ… không ai biết.
```

**`T195`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[dryly] → [sarcastic] → [wryly]` · ghi chú gốc: *Đóng cảnh Tân đến*) -> `voice/locked-2026-12-27/NGUOI_DAN/T195_NGUOI_DAN_7d8f51253031.wav`
```text
[dryly] Tân đi rồi. Huyền ngồi lại một mình. Sung sướng trong lòng. Cô vừa làm một người đàn ông ham muốn mình. Ngây ngất trong ba phút. Bằng cái trò học trên báo. Người ta gọi là sex-appeal. [sarcastic] Nói tiếng Tây nghe mỹ thuật. Nói tiếng mẹ đẻ thành khiêu dâm. [wryly] Ba phút ấy, Huyền thắng. Thắng mà không ai biết.
```

**`T196.901`** (`NGƯỜI DẪN` · nghỉ 0,65 s · ghi chú gốc: *CH-9 tả cảnh*) -> `voice/locked-2026-12-27/NGUOI_DAN/T196.901_NGUOI_DAN_1d8360c37f22.wav`
```text
Tối ấy Kim về nhà, ngồi vào bàn ăn. Huyền đang gắp thức ăn, đôi đũa dừng giữa chừng.
```

**`T196`** (`KIM` · nghỉ 0,65 s · `[clipped]`) -> `voice/locked-2026-12-27/KIM/T196_KIM_58a607c6a404.wav`
```text
[clipped] Mợ như thế thì khỉ thật. Người ta lịch sự, đem xe hơi đến đón tôi, tôi đã nhận lời trước, mà mợ tiếp đãi nhạt nhẽo thế à? Chó cũng không nhịn được.
```

**`T197`** (`HUYỀN` · nghỉ 0,45 s · `[guarded]`) -> `voice/locked-2026-12-27/HUYEN/T197_HUYEN_585a1f354f3f.wav`
```text
[guarded] Anh không có nhà thì em làm thế nào? Người ta chưa thân, em giữ ý là phải chứ.
```

**`T198`** (`KIM` · nghỉ 0,75 s · `[sarcastic] → [smug]`) -> `voice/locked-2026-12-27/KIM/T198_KIM_4b53392d1b79.wav`
```text
[sarcastic] Thì mợ cứ tiếp người ta mặn mà hơn nữa thì đã sao? Mợ là nhà quê đấy à? Mợ ngu đần xưa nay à? [smug] Bạn học cũ của tôi, mợ nghe ra chưa? Sống đời mới, Âu hóa, mà không biết tiếp bạn chồng cho lịch sự thì phí cả hai tiếng tân thời.
```

**`T199`** (`HUYỀN` · nghỉ 0,45 s · `[dryly]`) -> `voice/locked-2026-12-27/HUYEN/T199_HUYEN_9cf5844fe447.wav`
```text
[dryly] Em chỉ nhà quê thế thôi. Anh muốn em mặn mà đến đâu nữa?
```

**`T200`** (`KIM` · nghỉ 0,65 s · `[clipped]`) -> `voice/locked-2026-12-27/KIM/T200_KIM_20969897e798.wav`
```text
[clipped] Đến đâu là việc của mợ. Đừng làm anh mất mặt. Bạn học cũ của anh, mợ tiếp cho chu đáo, đừng để người ta cười nhà mình cổ hủ.
```

**`T200.01`** (`NGƯỜI DẪN` · nghỉ 0,65 s · ghi chú gốc: *Giấu cười*) -> `voice/locked-2026-12-27/NGUOI_DAN/T200.01_NGUOI_DAN_f5bda53f96cc.wav`
```text
Huyền cúi xuống chén cơm, giấu một nụ cười rất nhỏ. Kim vẫn ăn, không thấy vợ vừa được chính chồng cấp phép tự do.
```

**`T201`** (`NGƯỜI DẪN` · nghỉ 0,55 s · `[dryly]` · ghi chú gốc: *Âu hóa*) -> `voice/locked-2026-12-27/NGUOI_DAN/T201_NGUOI_DAN_816fe54f2e1d.wav`
```text
[dryly] Kim mắng vợ rất Âu hóa: chồng vắng nhà, vợ phải tiếp bạn chồng mặn mà hơn.
```

**`T201.01`** (`NGƯỜI DẪN` · nghỉ 0,55 s · `[wryly]` · ghi chú gốc: *Văn minh*) -> `voice/locked-2026-12-27/NGUOI_DAN/T201.01_NGUOI_DAN_a2bdb5ff7881.wav`
```text
[wryly] Không nghi ngờ. Không cổ hủ. Không làm mất mặt chồng.
```

**`T201.02`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[quietly]` · ghi chú gốc: *Sướng thầm*) -> `voice/locked-2026-12-27/NGUOI_DAN/T201.02_NGUOI_DAN_158c23bd8609.wav`
```text
[quietly] Huyền nghe mà sướng thầm. Từ lần sau, Tân đến, cô tự do đủ đường mà chồng không nghi.
```

**`T201.03`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[sarcastic]` · ghi chú gốc: *Mở cửa*) -> `voice/locked-2026-12-27/NGUOI_DAN/T201.03_NGUOI_DAN_610549463fd5.wav`
```text
[sarcastic] Hóa ra lễ giáo không khóa cửa ngoại tình… Nó chỉ đòi cánh cửa phải mang nhãn văn minh.
```

**`T201.04`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[conversational] → [mischievously]` · ghi chú gốc: *Dẫn vào thơ*) -> `voice/locked-2026-12-27/NGUOI_DAN/T201.04_NGUOI_DAN_726dd28a0134.wav`
```text
[conversational, steady] Đến nước này thì tôi cũng cạn lời với sếp Kim thật rồi. Thôi thì chẳng biết nói gì hơn. [mischievously] Xin dành tặng riêng sếp một bài thơ. Mong rằng nghe xong… Sếp sẽ hiểu được đôi điều.
```

**`T201.05`** (`NGƯỜI DẪN` · nghỉ 0,45 s · `[mischievously, steady, reciting poetry]` · ghi chú gốc: *Thơ Kim về*) -> `voice/locked-2026-12-27/NGUOI_DAN/T201.05_NGUOI_DAN_0bdb54f2f747.wav`
```text
[mischievously, steady, reciting poetry] Chiều về Kim nổi cơn la.
```

**`T201.06`** (`NGƯỜI DẪN` · nghỉ 0,45 s · `[dryly, steady, reciting poetry]` · ghi chú gốc: *Thơ Kim về*) -> `voice/locked-2026-12-27/NGUOI_DAN/T201.06_NGUOI_DAN_a5b05974d632.wav`
```text
[dryly, steady, reciting poetry] Trách Huyền tiếp khách sao mà nhạt ghê.
```

**`T201.07`** (`NGƯỜI DẪN` · nghỉ 0,45 s · `[steady, reciting poetry]` · ghi chú gốc: *Thơ Kim về*) -> `voice/locked-2026-12-27/NGUOI_DAN/T201.07_NGUOI_DAN_f13e789642df.wav`
```text
[steady, reciting poetry] Khách sang phải biết vỗ về.
```

**`T201.08`** (`NGƯỜI DẪN` · nghỉ 0,45 s · `[steady, reciting poetry]` · ghi chú gốc: *Thơ Kim về*) -> `voice/locked-2026-12-27/NGUOI_DAN/T201.08_NGUOI_DAN_0275c5c6387b.wav`
```text
[steady, reciting poetry] Phải cho người ta muốn về lại thăm.
```

**`T201.09`** (`NGƯỜI DẪN` · nghỉ 0,45 s · `[wryly, steady, reciting poetry]` · ghi chú gốc: *Thơ Kim về*) -> `voice/locked-2026-12-27/NGUOI_DAN/T201.09_NGUOI_DAN_1ec1537fab69.wav`
```text
[wryly, steady, reciting poetry] Huyền nghe trong dạ mừng thầm.
```

**`T201.10`** (`NGƯỜI DẪN` · nghỉ 0,45 s · `[dryly, steady, reciting poetry]` · ghi chú gốc: *Thơ Kim về*) -> `voice/locked-2026-12-27/NGUOI_DAN/T201.10_NGUOI_DAN_5cbf6be9ceac.wav`
```text
[dryly, steady, reciting poetry] Tưởng đâu bị mắng, ai ngờ được tha.
```

**`T201.11`** (`NGƯỜI DẪN` · nghỉ 0,45 s · `[steady, reciting poetry]` · ghi chú gốc: *Thơ Kim về*) -> `voice/locked-2026-12-27/NGUOI_DAN/T201.11_NGUOI_DAN_ff5f4bc4b94a.wav`
```text
[steady, reciting poetry] Từ nay Tân cứ ghé nhà.
```

**`T201.12`** (`NGƯỜI DẪN` · nghỉ 0,45 s · `[steady, reciting poetry]` · ghi chú gốc: *Thơ Kim về*) -> `voice/locked-2026-12-27/NGUOI_DAN/T201.12_NGUOI_DAN_c89e940c7fea.wav`
```text
[steady, reciting poetry] Chẳng lo chồng hỏi, chẳng màng chồng nghi.
```

**`T201.13`** (`NGƯỜI DẪN` · nghỉ 0,45 s · `[dryly, steady, reciting poetry]` · ghi chú gốc: *Thơ Kim về*) -> `voice/locked-2026-12-27/NGUOI_DAN/T201.13_NGUOI_DAN_611f6cd731b7.wav`
```text
[dryly, steady, reciting poetry] Kim còn khuyến khích Tân đi.
```

**`T201.14`** (`NGƯỜI DẪN` · nghỉ 0,45 s · `[wryly, steady, reciting poetry]` · ghi chú gốc: *Thơ Kim về*) -> `voice/locked-2026-12-27/NGUOI_DAN/T201.14_NGUOI_DAN_1cf7af8805bd.wav`
```text
[wryly, steady, reciting poetry] Khách sang cứ đến, ngại gì mà không.
```

**`T201.15`** (`NGƯỜI DẪN` · nghỉ 0,45 s · `[steady, reciting poetry]` · ghi chú gốc: *Thơ Kim về*) -> `voice/locked-2026-12-27/NGUOI_DAN/T201.15_NGUOI_DAN_1c7cb7b51237.wav`
```text
[steady, reciting poetry] Tưởng mình dạy vợ thành công.
```

**`T201.16`** (`NGƯỜI DẪN` · nghỉ 0,45 s · `[steady, reciting poetry]` · ghi chú gốc: *Thơ Kim về*) -> `voice/locked-2026-12-27/NGUOI_DAN/T201.16_NGUOI_DAN_64732fe1fb46.wav`
```text
[steady, reciting poetry] Nào ngờ vợ hiểu còn thông hơn thầy.
```

**`T201.17`** (`NGƯỜI DẪN` · nghỉ 0,45 s · `[sarcastic, steady, reciting poetry]` · ghi chú gốc: *Thơ Kim về*) -> `voice/locked-2026-12-27/NGUOI_DAN/T201.17_NGUOI_DAN_41b7a62d8331.wav`
```text
[sarcastic, steady, reciting poetry] Văn minh thời đại là đây.
```

**`T201.18`** (`NGƯỜI DẪN` · nghỉ 0,45 s · `[dryly, steady, reciting poetry]` · ghi chú gốc: *Thơ Kim về*) -> `voice/locked-2026-12-27/NGUOI_DAN/T201.18_NGUOI_DAN_8edb5f4c5071.wav`
```text
[dryly, steady, reciting poetry] Khách víp mà đến phải đầy nhiệt tâm.
```

**`T201.19`** (`NGƯỜI DẪN` · nghỉ 0,45 s · `[steady, reciting poetry]` · ghi chú gốc: *Thơ Kim về*) -> `voice/locked-2026-12-27/NGUOI_DAN/T201.19_NGUOI_DAN_abf6661674a3.wav`
```text
[steady, reciting poetry] Chồng lo tiếp đón ân cần.
```

**`T201.20`** (`NGƯỜI DẪN` · nghỉ 0,45 s · `[steady, reciting poetry]` · ghi chú gốc: *Thơ Kim về*) -> `voice/locked-2026-12-27/NGUOI_DAN/T201.20_NGUOI_DAN_371cf79e04fc.wav`
```text
[steady, reciting poetry] Vợ lo giữ khách đôi lần ghé chơi.
```

**`T201.21`** (`NGƯỜI DẪN` · nghỉ 0,45 s · `[wryly, steady, reciting poetry]` · ghi chú gốc: *Thơ Kim về*) -> `voice/locked-2026-12-27/NGUOI_DAN/T201.21_NGUOI_DAN_74b13f4b8c6b.wav`
```text
[wryly, steady, reciting poetry] Chồng thì cứ tưởng mình tinh.
```

**`T201.22`** (`NGƯỜI DẪN` · nghỉ 0,45 s · `[steady, reciting poetry]` · ghi chú gốc: *Thơ Kim về*) -> `voice/locked-2026-12-27/NGUOI_DAN/T201.22_NGUOI_DAN_9e1d149014af.wav`
```text
[steady, reciting poetry] Dạy người văn minh, tự mình mở đường.
```

**`T201.23`** (`NGƯỜI DẪN` · nghỉ 0,45 s · `[steady, reciting poetry]` · ghi chú gốc: *Thơ Kim về*) -> `voice/locked-2026-12-27/NGUOI_DAN/T201.23_NGUOI_DAN_9ab022450c0a.wav`
```text
[steady, reciting poetry] Văn minh nghe thật phi thường.
```

**`T201.24`** (`NGƯỜI DẪN` · nghỉ 0,45 s · `[sarcastic, steady, reciting poetry]` · ghi chú gốc: *Thơ Kim về*) -> `voice/locked-2026-12-27/NGUOI_DAN/T201.24_NGUOI_DAN_493a1e363b4c.wav`
```text
[sarcastic, steady, reciting poetry] Khách chưa cần gọi, chồng nhường lối vô.
```

**`T201.25`** (`NGƯỜI DẪN` · nghỉ 0,65 s · ghi chú gốc: *Chuyển*) -> `voice/locked-2026-12-27/NGUOI_DAN/T201.25_NGUOI_DAN_bbdb003e36b8.wav`
```text
Từ hôm ấy, Tân đến nhà Kim thường hơn cả họ hàng ngày giỗ. Huyền tiếp mặn mà hơn: rót rượu, gắp thức ăn, cười đúng lúc, ngồi gần vừa đủ để Kim thấy văn minh, Tân thấy dậy sóng. Kim hài lòng lắm, tưởng vợ mình vừa tốt nghiệp khóa phu nhân tân thời.
```

**`T201.26`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[quietly] → [wryly]` · ghi chú gốc: *Kim kéo ghế*) -> `voice/locked-2026-12-27/NGUOI_DAN/T201.26_NGUOI_DAN_42dffd93d211.wav`
```text
[quietly] Kim kéo ghế lại gần hơn một chút. Chỉ một chút thôi. Đủ để Huyền ngồi sát Tân. Đủ để rót rượu không phải với tay. Kim cười hài lòng. Chỗ ngồi đã xếp xong. [wryly] Phần còn lại, để văn minh lo.
```

**`T202`** (`KIM` · nghỉ 0,45 s · `[smug]`) -> `voice/locked-2026-12-27/KIM/T202_KIM_7f99badb6ae8.wav`
```text
[smug] Tốt lắm, thế mới phải. Vợ anh giờ ra dáng phu nhân tân thời rồi.
```

**`T202.01`** (`NGƯỜI DẪN` · nghỉ 0,65 s · ghi chú gốc: *Nói chuyện riêng*) -> `voice/locked-2026-12-27/NGUOI_DAN/T202.01_NGUOI_DAN_79f3a5c85acc.wav`
```text
Một sáng chủ nhật khác, Kim vắng nhà, Tân đến chơi. Lần này không có chồng ngồi giữa, hai người nói chuyện riêng rất lâu.
```

**`T202.02`** (`HUYỀN` · nghỉ 0,45 s · `[curious]`) -> `voice/locked-2026-12-27/HUYEN/T202.02_HUYEN_467c6b79eabc.wav`
```text
[curious] Anh kén quá nên mãi chưa lấy vợ nữa phải không?
```

**`T203`** (`TÂN` · nghỉ 0,75 s · `[smooth]`) -> `voice/locked-2026-12-27/TAN/T203_TAN_eeeb252e7251.wav`
```text
[smooth] Chị đoán nhầm rồi. Tôi không kén… Tôi chỉ nghĩ về ái tình khác người ta thôi.
```

**`T203.01`** (`TÂN` · nghỉ 0,65 s · `[smooth]`) -> `voice/locked-2026-12-27/TAN/T203.01_TAN_343b598806e0.wav`
```text
[smooth] Yêu nhau mà cưới nhau. Rồi lại chán nhau. Hôn nhân làm hại ái tình. Thà cứ khổ vì nhau… thế mới là yêu.
```

**`T204`** (`HUYỀN` · nghỉ 0,45 s) -> `voice/locked-2026-12-27/HUYEN/T204_HUYEN_5b650892cbae.wav`
```text
Anh nghĩ thế, ai dám yêu anh nữa?
```

**`T205`** (`TÂN` · nghỉ 0,75 s · `[smooth]`) -> `voice/locked-2026-12-27/TAN/T205_TAN_9bf9e166b5a4.wav`
```text
[smooth] Đấy là khổ tâm của tôi. Tiền có. Gia thế có. Học thức có. Chỉ lòng yêu là không có. Người mình muốn yêu thì không được yêu. Yêu nhau phải hiểu nhau. Mà hiểu nhau đâu có dễ.
```

**`T205.01`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[dryly] → [sarcastic]` · ghi chú gốc: *Red flag*) -> `voice/locked-2026-12-27/NGUOI_DAN/T205.01_NGUOI_DAN_25452985e20d.wav`
```text
[dryly] Nói theo thời nay. Đây là rét flác to đùng. Hồ sơ Tin-đơ mà ghi thế này. Không tìm mối quan hệ nghiêm túc. Chỉ tìm mối quan hệ ngắn hạn. [sarcastic] Huyền nghe mà không chạy. Cô còn thấy hắn khổ tâm. Cờ đỏ cắm ngay trước mặt. Cô tưởng cờ hội.
```

**`T206.901`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[low tone]` · ghi chú gốc: *CH-9 tả cảnh*) -> `voice/locked-2026-12-27/NGUOI_DAN/T206.901_NGUOI_DAN_0f7e1e30d907.wav`
```text
[low tone] Lúc cáo lui, Tân giữ tay Huyền lâu hơn phép lịch sự. Huyền biết. Cô không rút tay lại.
```

**`T206`** (`NGƯỜI DẪN` · nghỉ 0,55 s · ghi chú gốc: *Còi xe*) -> `voice/locked-2026-12-27/NGUOI_DAN/T206_NGUOI_DAN_0c49520ac735.wav`
```text
Mỗi lần Tân đến hay ra đi, động cơ ô tô nổ ran ngoài cổng như tim Huyền hồi hộp trong ngực.
```

**`T206.03`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[dryly]` · ghi chú gốc: *Chồng hoàn toàn*) -> `voice/locked-2026-12-27/NGUOI_DAN/T206.03_NGUOI_DAN_bce2b3b2e580.wav`
```text
[dryly] Người chồng hoàn toàn trong mắt Huyền lúc ấy phải vô tâm, hết sức tin vợ, mù cả hai mắt, điếc cả hai tai.
```

**`T206.04`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[sarcastic]` · ghi chú gốc: *Mỹ thuật*) -> `voice/locked-2026-12-27/NGUOI_DAN/T206.04_NGUOI_DAN_c598af9df560.wav`
```text
[sarcastic] Kim có đủ, lại kín đáo rất mỹ thuật.
```

**`T206.05`** (`NGƯỜI DẪN` · nghỉ 0,65 s · ghi chú gốc: *Chuyển*) -> `voice/locked-2026-12-27/NGUOI_DAN/T206.05_NGUOI_DAN_aa265393ba9a.wav`
```text
Một buổi chiều, Tân đến nhà Kim. Không ăn cơm. Không mời tiệc. Chỉ ngồi xoay chìa khóa ô tô trong tay. Cười như người vừa nghĩ ra một kế hoạch rất đứng đắn.
```

**`T207`** (`TÂN` · nghỉ 0,75 s · `[smooth]`) -> `voice/locked-2026-12-27/TAN/T207_TAN_a033d451950e.wav`
```text
[smooth] Anh Kim này. Bà Hội là vợ một người bạn quá cố của tôi. Góa chồng sáu năm nay. Từ Ninh Bình lên Hà Nội ít ngày. Muốn tôi dùng xe đưa đi thăm động Tam Thanh. Tôi mời chị nhà đi cùng. Hai người đàn bà có bạn đường cho vui. Tôi cũng khỏi mang tiếng thị phi.
```

**`T208`** (`HUYỀN` · nghỉ 0,45 s) -> `voice/locked-2026-12-27/HUYEN/T208_HUYEN_1d31a986ee3d.wav`
```text
Đi xa thế, lại không có anh Kim, em thấy bất tiện lắm.
```

**`T209`** (`KIM` · nghỉ 0,75 s · `[smug]`) -> `voice/locked-2026-12-27/KIM/T209_KIM_299d6b58b59c.wav`
```text
[smug] Bất tiện cái gì? Ba người đi với nhau. Có bà Hội làm chứng. Ai nói được gì? Mợ đừng hủ bại nữa. Sống đời mới. Âu hóa. Mà cứ nghi ngờ như người cổ thì còn gì là lịch sự. Tôi giao vợ tôi cho anh Tân. Anh nhớ lái cẩn thận. Đường Lạng Sơn rừng núi. Đừng phóng bạt mạng.
```

**`T210`** (`TÂN` · nghỉ 0,65 s · `[smooth]`) -> `voice/locked-2026-12-27/TAN/T210_TAN_d9b23135fbf6.wav`
```text
[smooth] Anh yên tâm. Sáng mai bảy giờ tôi đánh xe đến. Chị nhà sửa soạn sẵn. Mời bà Hội uống chén nước rồi đi ngay. Đi ba giờ. Về ba giờ. Sẩm tối đã về Hà Nội rồi.
```

**`T211`** (`NGƯỜI DẪN` · nghỉ 0,55 s · `[wryly]` · ghi chú gốc: *Phải phép*) -> `voice/locked-2026-12-27/NGUOI_DAN/T211_NGUOI_DAN_4fcf3f3e1da0.wav`
```text
[wryly] Huyền cãi chồng một câu cho phải phép. Trong bụng sướng mê tơi. Sáng mai. Bảy giờ. Một chiếc ô tô. Một tấm bình phong tên bà Hội. Và một ngày dài không có chồng ngồi giữa.
```

**`T211.02`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[low, steady] → [icy]` · ghi chú gốc: *Hook*) -> `voice/locked-2026-12-27/NGUOI_DAN/T211.02_NGUOI_DAN_91dfa18015a5.wav`
```text
[low, steady] Anh ta không biết. Sáng mai chiếc ô tô ấy sẽ đưa Huyền lên đồi cỏ Tam Thanh. Nơi bà Hội ngủ gật dưới gốc cây. [icy] Còn Tân thì thức rất tỉnh.
```

### `SC-11` — Picnic đồi cỏ và chiếc xe bên cánh đồng · `T211.902–T220.03.901`
**Cổng ngữ cảnh 5 lớp (`voice-director`):**
- *1. Không gian & mic:* Đồi cỏ Tam Thanh lộng gió (`T212–T215.02`, thoáng ấm) → khoang ô tô đêm dưới cây gạo (`T216–T220.03`, cực gần mic `hushed`/`whisper`).
- *2. Thể loại / Safe zone:* Cấm gợi dục/rên thở trực diện (`T216.002–T216.003.04` kể bằng vệt son, hơi nước kính xe); mỉa nhẹ duy nhất với sự ngủ gật của bà Hội/sếp Kim.
- *3. Tâm lý, muốn/giấu & arc:* Huyền giằng xé rồi buông phòng vệ, tỉnh táo dần ở `T218` hỏi chuyện tương lai; Tân khéo léo giữ lời hứa rỗng không ngày giờ.
- *4. POV / trích lời trực tiếp:* Người kể công bằng, không bênh ngoại tình cũng không kết tội rẻ (`T219.02–T219.02.05`).
- *5. Bàn giao `06`/`06b` & `stability`:* `SFX-113` gió núi, `SFX-149` tiếng ho bà Hội cắt ngang nụ hôn, `SFX-72` dế đêm; `BGM-45` rút sạch trong xe đêm; target `stability=0.44` (`T216.002–003.03=0.39–0.40`).
- **Diễn xuất:** Rất tiết chế ở đoạn xe đỗ; giữ giọng người kể đều và kín đáo, đúng chuẩn reach-safe. *(Cấm lặp: Tuyệt đối không rên thở, không đọc gợi dục lộ liễu, không cười cợt.)*
- **Âm thanh / nhịp cảnh:** Động cơ ô tô cổ `SFX-106`, gió đồi cỏ, tiếng vải lụa khẽ, gió cánh đồng đêm, bình minh lạnh.

**`T211.902`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[measured]` · ghi chú gốc: *Chuyển cảnh văn học*) -> `voice/locked-2026-12-27/NGUOI_DAN/T211.902_NGUOI_DAN_720026c1c003.wav`
```text
[measured] Sáng hôm sau, ngoài cổng nhà Kim, sương còn đọng trên mui xe; động cơ vừa nổ máy, bánh xe đã lăn khỏi phố.
```

**`T212`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[warmly]` · ghi chú gốc: *Đường Lạng Sơn*) -> `voice/locked-2026-12-27/NGUOI_DAN/T212_NGUOI_DAN_6ca33da4e051.wav`
```text
[warmly] Chiếc xe đưa ba người rời Hà Nội, hướng về phía Lạng Sơn. Phố phường dần lùi lại phía sau.
```

**`T212.01`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[measured]` · ghi chú gốc: *Đường Lạng Sơn*) -> `voice/locked-2026-12-27/NGUOI_DAN/T212.01_NGUOI_DAN_f3e1cc4f350f.wav`
```text
[measured] Nhường chỗ cho những triền núi xanh nối nhau đến tận chân trời. Con đường quanh co uốn lượn giữa núi rừng. Lúc ẩn dưới bóng cây.
```

**`T212.02`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[steady]` · ghi chú gốc: *Đường Lạng Sơn*) -> `voice/locked-2026-12-27/NGUOI_DAN/T212.02_NGUOI_DAN_7119881b8f6c.wav`
```text
[steady] Lúc mở ra trước những thung lũng ngập nắng. Huyền ngồi bên cửa sổ. Để mặc làn gió mát thổi tung những lọn tóc.
```

**`T212.03`** (`NGƯỜI DẪN` · nghỉ 0,65 s · ghi chú gốc: *Đường Lạng Sơn*) -> `voice/locked-2026-12-27/NGUOI_DAN/T212.03_NGUOI_DAN_15de05a7df55.wav`
```text
Tà áo dài xanh ngọc khẽ bay theo từng nhịp xe. Thỉnh thoảng, cô quay sang Tân. Hai ánh mắt vừa chạm nhau đã vội nhìn đi nơi khác.
```

**`T212.04`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[low, steady]` · ghi chú gốc: *Đường Lạng Sơn*) -> `voice/locked-2026-12-27/NGUOI_DAN/T212.04_NGUOI_DAN_7b9b6ade0543.wav`
```text
[steady] Chẳng ai nói gì. Nhưng dường như cả hai đều hiểu… chuyến đi này không đơn thuần chỉ để ngắm cảnh.
```

**`T212.005`** (`NGƯỜI DẪN` · nghỉ 0,55 s · ghi chú gốc: *Bà Hội say xe*) -> `voice/locked-2026-12-27/NGUOI_DAN/T212.005_NGUOI_DAN_d383afcb9356.wav`
```text
Chỉ tội nghiệp bà Hội. Đường núi quanh co khiến bà chóng mặt. Người mệt lả. Bà đành ngả lưng xuống ghế. Dặn hai cháu cứ tự nhiên ngắm cảnh. Đừng bận tâm đến mình.
```

**`T212.006`** (`NGƯỜI DẪN` · nghỉ 0,55 s · `[warmly] → [dryly]` · ghi chú gốc: *Đắp khăn*) -> `voice/locked-2026-12-27/NGUOI_DAN/T212.006_NGUOI_DAN_a8c0cdd47043.wav`
```text
[warmly] Huyền ân cần lấy chiếc khăn choàng đắp lên vai bà. Bà Hội mỉm cười cảm ơn. Rồi nhắm mắt nghỉ ngơi. [dryly] Chẳng bao lâu, tiếng thở đều đều đã cho biết bà ngủ say.
```

**`T212.01`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[measured]` · ghi chú gốc: *Đồi cỏ Tam Thanh*) -> `voice/locked-2026-12-27/NGUOI_DAN/T212.01_dup2_NGUOI_DAN_2f246d6a9397.wav`
```text
[measured] Đến vùng đồi cỏ Tam Thanh, cả ba dừng xe nghỉ chân. Giữa khoảng trời rộng lớn, một tấm khăn picnic được trải dưới bóng cây. Rượu đỏ, đồ ăn và trái cây lần lượt được bày ra.
```

**`T212.01.01`** (`NGƯỜI DẪN` · nghỉ 0,65 s · ghi chú gốc: *Đồi cỏ Tam Thanh*) -> `voice/locked-2026-12-27/NGUOI_DAN/T212.01.01_NGUOI_DAN_cef2a0d808ef.wav`
```text
Nhưng bà Hội vẫn chưa hết mệt. Bà chọn một gốc cây râm mát. Nằm xuống nghỉ thêm.
```

**`T212.01.02`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[dryly] → [sarcastic]` · ghi chú gốc: *Đồi cỏ Tam Thanh*) -> `voice/locked-2026-12-27/NGUOI_DAN/T212.01.02_NGUOI_DAN_737abfc8ff01.wav`
```text
[dryly] Kể cũng lạ. Sếp Kim cẩn thận cử người đi theo để giữ gìn khuôn phép. [sarcastic] Nào ngờ người giữ khuôn phép lại ngủ ngon lành nhất chuyến đi.
```

**`T212.01.03`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[wryly]` · ghi chú gốc: *Đồi cỏ Tam Thanh*) -> `voice/locked-2026-12-27/NGUOI_DAN/T212.01.03_NGUOI_DAN_c34c978bbff4.wav`
```text
[wryly] Thành thử, có bà Hội đi cùng hay không… lúc này cũng chẳng khác nhau là mấy.
```

**`T213`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[softly] → [measured]` · ghi chú gốc: *Bên thung lũng*) -> `voice/locked-2026-12-27/NGUOI_DAN/T213_NGUOI_DAN_4410fe4aced8.wav`
```text
[measured] Thấy bà Hội đã ngủ say, Tân rủ Huyền đi dạo một lát. Cô thoáng nhìn về phía gốc cây. Rồi nhẹ nhàng gật đầu. [measured] Hai người men theo con đường nhỏ phủ đầy cỏ dại. Đi xa dần khỏi chỗ nghỉ. Tiếng nói chuyện ban đầu còn rộn ràng. Rồi thưa dần. Cuối cùng, cả hai dừng lại bên một phiến đá lớn. Nơi có thể nhìn xuống thung lũng xanh trải dài phía dưới.
```

**`T213.001`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[measured]` · ghi chú gốc: *Gió núi*) -> `voice/locked-2026-12-27/NGUOI_DAN/T213.001_NGUOI_DAN_1daf3b5ede31.wav`
```text
[measured] Gió từ thung lũng thổi lên. Mang theo hơi mát của núi rừng. Huyền đưa tay giữ mái tóc đang bay.
```

**`T213.001.01`** (`NGƯỜI DẪN` · nghỉ 0,65 s · ghi chú gốc: *Gió núi*) -> `voice/locked-2026-12-27/NGUOI_DAN/T213.001.01_NGUOI_DAN_1acc1e066eef.wav`
```text
Mắt hướng về phía xa. Tân đứng bên cạnh. Nhưng chẳng còn tâm trí nào ngắm cảnh.
```

**`T213.001.02`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[quietly]` · ghi chú gốc: *Gió núi*) -> `voice/locked-2026-12-27/NGUOI_DAN/T213.001.02_NGUOI_DAN_d048fdd5a14a.wav`
```text
[quietly] Ánh mắt hắn cứ dừng lại trên gương mặt Huyền. Cô biết điều đó. Một người phụ nữ tinh ý như Huyền.
```

**`T213.001.03`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[steady]` · ghi chú gốc: *Gió núi*) -> `voice/locked-2026-12-27/NGUOI_DAN/T213.001.03_NGUOI_DAN_8972e441e9c8.wav`
```text
[steady] Làm sao không nhận ra ánh mắt của một người đàn ông đang dành cho mình. Thế nhưng lần này… cô không né tránh.
```

**`T213.002`** (`NGƯỜI DẪN` · nghỉ 0,65 s · ghi chú gốc: *Giằng co*) -> `voice/locked-2026-12-27/NGUOI_DAN/T213.002_NGUOI_DAN_0a0341b15e2e.wav`
```text
Có những khoảnh khắc trong đời. Người ta biết rất rõ điều gì nên làm. Điều gì không nên làm.
```

**`T213.002.01`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[thoughtful]` · ghi chú gốc: *Giằng co*) -> `voice/locked-2026-12-27/NGUOI_DAN/T213.002.01_NGUOI_DAN_8268b71efbbb.wav`
```text
[thoughtful] Nhưng biết là một chuyện. Còn có đủ can đảm để quay lưng hay không… lại là chuyện khác.
```

**`T213.002.02`** (`NGƯỜI DẪN` · nghỉ 0,65 s · ghi chú gốc: *Giằng co*) -> `voice/locked-2026-12-27/NGUOI_DAN/T213.002.02_NGUOI_DAN_07f5b41c0a32.wav`
```text
Huyền cũng vậy. Cô biết mình đã có chồng. Biết người đàn ông đứng cạnh là bạn của Kim.
```

**`T213.002.03`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[low, steady]` · ghi chú gốc: *Giằng co*) -> `voice/locked-2026-12-27/NGUOI_DAN/T213.002.03_NGUOI_DAN_d00f69d98c40.wav`
```text
[thoughtful] Và biết rằng, nếu lúc này quay về bên bà Hội. Mọi chuyện vẫn có thể dừng lại như chưa từng xảy ra. Nhưng chẳng hiểu vì sao, đôi chân cô cứ đứng yên.
```

**`T213.002.04`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[thoughtful] → [low, steady]` · ghi chú gốc: *Giằng co*) -> `voice/locked-2026-12-27/NGUOI_DAN/T213.002.04_NGUOI_DAN_790689cb3977.wav`
```text
[thoughtful] Có lẽ điều khiến Huyền sợ nhất lúc ấy. Không phải là Tân sẽ tiến thêm một bước… [thoughtful] mà là chính cô cũng đang mong hắn làm như vậy.
```

**`T213.003`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[measured]` · ghi chú gốc: *Khoảng cách*) -> `voice/locked-2026-12-27/NGUOI_DAN/T213.003_NGUOI_DAN_da3b40f65199.wav`
```text
[measured] Tân hôm nay khác hẳn vẻ bông đùa thường ngày. Hắn không còn những lời tán tỉnh nửa đùa nửa thật. Cũng chẳng cố làm Huyền bật cười.
```

**`T213.003.01`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[low tone]` · ghi chú gốc: *Khoảng cách*) -> `voice/locked-2026-12-27/NGUOI_DAN/T213.003.01_NGUOI_DAN_600d92fefd2e.wav`
```text
[thoughtful] Hắn chỉ lặng lẽ nhìn cô. Rồi chậm rãi đưa tay ra. Những ngón tay vừa chạm nhau, Huyền đã khẽ giật mình.
```

**`T213.003.02`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[slightly hushed]` · ghi chú gốc: *Khoảng cách*) -> `voice/locked-2026-12-27/NGUOI_DAN/T213.003.02_NGUOI_DAN_0cfc91c240bf.wav`
```text
Nhưng cô không rút tay lại. Giữa núi rừng rộng lớn, hai người đứng rất gần nhau. Gần đến mức chẳng ai còn muốn giả vờ.
```

**`T213.003.03`** (`NGƯỜI DẪN` · nghỉ 0,65 s · ghi chú gốc: *Khoảng cách*) -> `voice/locked-2026-12-27/NGUOI_DAN/T213.003.03_NGUOI_DAN_9d16518e1928.wav`
```text
Rằng đây chỉ là một cuộc dạo chơi bình thường.
```

**`T213.004`** (`NGƯỜI DẪN` · nghỉ 0,55 s · `[surprised]` · ghi chú gốc: *Tiếng động bất ngờ*) -> `voice/locked-2026-12-27/NGUOI_DAN/T213.004_NGUOI_DAN_bb6db4c67aa4.wav`
```text
[thoughtful] Bỗng từ phía gốc cây vọng lại một tiếng ho. Huyền giật mình quay đầu. Tân cũng lập tức buông tay.
```

**`T213.004.01`** (`NGƯỜI DẪN` · nghỉ 0,55 s · ghi chú gốc: *Tiếng động bất ngờ*) -> `voice/locked-2026-12-27/NGUOI_DAN/T213.004.01_NGUOI_DAN_1360e33b0b21.wav`
```text
Cả hai nhìn về phía bà Hội. Nhưng bà chỉ trở mình. Kéo lại chiếc khăn choàng rồi tiếp tục ngủ.
```

**`T213.004.02`** (`NGƯỜI DẪN` · nghỉ 0,55 s · `[gentle, close]` · ghi chú gốc: *Tiếng động bất ngờ*) -> `voice/locked-2026-12-27/NGUOI_DAN/T213.004.02_NGUOI_DAN_85e735b57268.wav`
```text
[thoughtful] Huyền thở nhẹ. Tân nhìn cô, nở một nụ cười. Và lần này, chính Huyền cũng bật cười theo.
```

**`T213.004.03`** (`NGƯỜI DẪN` · nghỉ 0,55 s · `[slightly hushed]` · ghi chú gốc: *Tiếng động bất ngờ*) -> `voice/locked-2026-12-27/NGUOI_DAN/T213.004.03_NGUOI_DAN_074ac3e87d18.wav`
```text
Tiếng cười rất khẽ. Nhưng đủ để xóa đi chút ngượng ngùng còn sót lại giữa hai người.
```

**`T213.01`** (`NGƯỜI DẪN` · nghỉ 0,75 s · ghi chú gốc: *Nụ hôn đầu*) -> `voice/locked-2026-12-27/NGUOI_DAN/T213.01_NGUOI_DAN_141daa386828.wav`
```text
Khi tiếng cười lắng xuống, Tân vẫn đứng đó. Bàn tay chưa rời khỏi tay Huyền. Hắn nhìn cô như chờ đợi một câu trả lời.
```

**`T213.01.01`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[thoughtful]` · ghi chú gốc: *Nụ hôn đầu*) -> `voice/locked-2026-12-27/NGUOI_DAN/T213.01.01_NGUOI_DAN_8fd57ca3ebbb.wav`
```text
[thoughtful] Huyền cúi mắt. Trong một thoáng, hình ảnh Kim chợt hiện lên trong đầu. Người chồng vẫn tin tưởng vợ.
```

**`T213.01.02`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[measured]` · ghi chú gốc: *Nụ hôn đầu*) -> `voice/locked-2026-12-27/NGUOI_DAN/T213.01.02_NGUOI_DAN_f78b1a867a7a.wav`
```text
[measured] Vẫn nghĩ rằng chuyến đi này chỉ là một cuộc dạo chơi vô hại. Cô khẽ ngước nhìn Tân. Và rồi, khi hắn nghiêng người lại gần… Huyền không tránh.
```

**`T213.01.03`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[gentle, close]` · ghi chú gốc: *Nụ hôn đầu*) -> `voice/locked-2026-12-27/NGUOI_DAN/T213.01.03_NGUOI_DAN_670fcaae2e19.wav`
```text
[gentle, close] Nụ hôn đầu tiên diễn ra giữa một buổi chiều đầy gió. Trên ngọn đồi vắng. Cách không xa nơi bà Hội vẫn đang ngủ say.
```

**`T213.01.04`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[low, steady]` · ghi chú gốc: *Nụ hôn đầu*) -> `voice/locked-2026-12-27/NGUOI_DAN/T213.01.04_NGUOI_DAN_a3ca8482ad07.wav`
```text
[low, steady] Khi hai người rời nhau, Huyền im lặng rất lâu. Cô hiểu, từ giây phút ấy… có những điều đã không còn như trước nữa.
```

**`T213.02`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[thoughtful] → [measured]` · ghi chú gốc: *Lời bình*) -> `voice/locked-2026-12-27/NGUOI_DAN/T213.02_NGUOI_DAN_3e279ab345c3.wav`
```text
[thoughtful] Người ta vẫn bảo. Ranh giới giữa tình bạn và tình yêu đôi khi chỉ cách nhau một bước chân. [measured] Nhưng với Huyền và Tân, bước chân ấy lại đưa họ sang một con đường khác.
```

**`T213.02.01`** (`NGƯỜI DẪN` · nghỉ 0,75 s · ghi chú gốc: *Lời bình*) -> `voice/locked-2026-12-27/NGUOI_DAN/T213.02.01_NGUOI_DAN_50727502429c.wav`
```text
Một con đường mà cả hai đều biết là không nên đi. Nhưng cuối cùng vẫn lựa chọn. Còn sếp Kim đáng kính của chúng ta thì sao?
```

**`T213.02.02`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[dryly] → [sarcastic]` · ghi chú gốc: *Lời bình*) -> `voice/locked-2026-12-27/NGUOI_DAN/T213.02.02_NGUOI_DAN_1fd83bea021f.wav`
```text
[dryly] Giờ này, có lẽ ông vẫn đang yên tâm. Vì đã cử được bà Hội đi cùng để trông nom vợ. [sarcastic] Chỉ tiếc rằng, người được giao nhiệm vụ giữ cửa lại ngủ quá say.
```

**`T213.02.03`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[low, steady]` · ghi chú gốc: *Lời bình*) -> `voice/locked-2026-12-27/NGUOI_DAN/T213.02.03_NGUOI_DAN_b5d2787e40e8.wav`
```text
[thoughtful] Mà khi bà tỉnh dậy… có một cánh cửa khác đã mở ra. Chẳng ai còn đóng lại được nữa.
```

**`T214`** (`HUYỀN` · nghỉ 0,35 s · `[hesitant]` · ghi chú gốc: *Bối rối, giọng nhỏ*) -> `voice/locked-2026-12-27/HUYEN/T214_HUYEN_28403232f812.wav`
```text
[hesitant] Anh Tân… Chúng mình đang làm gì thế này? Nếu anh Kim biết được thì…
```

**`T215`** (`TÂN` · nghỉ 0,65 s · `[smooth] → [softly] → [confident]` · ghi chú gốc: *Trầm giọng, dịu dàng*) -> `voice/locked-2026-12-27/TAN/T215_TAN_591b723d15db.wav`
```text
[smooth] Huyền, em có bao giờ tự hỏi. Mình đã sống bao lâu chỉ để làm một người vợ ngoan chưa? Còn những điều em mong muốn. Những rung động trong lòng em. Có ai thực sự quan tâm không? [softly] Anh không biết Kim đã nhìn em như thế nào. Nhưng với anh, em không chỉ là vợ của một người bạn. [confident, smooth] Em là Huyền. Là người phụ nữ khiến anh không thể ngừng nghĩ đến.
```

**`T215.01`** (`NGƯỜI DẪN` · nghỉ 0,65 s · ghi chú gốc: *Trở về thực tại*) -> `voice/locked-2026-12-27/NGUOI_DAN/T215.01_NGUOI_DAN_30a91142fbda.wav`
```text
Những lời ấy khiến Huyền lặng người. Đã bao lâu rồi cô mới được nghe những lời khiến trái tim mình rung động đến thế? Bỗng tiếng ho của bà Hội vang lên từ phía gốc cây.
```

**`T215.01.01`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[brisk]` · ghi chú gốc: *Trở về thực tại*) -> `voice/locked-2026-12-27/NGUOI_DAN/T215.01.01_NGUOI_DAN_a8ee176a4a8f.wav`
```text
Cả hai giật mình quay lại. Huyền vội chỉnh tà áo dài. Tân sửa lại ve áo vét trắng.
```

**`T215.01.02`** (`NGƯỜI DẪN` · nghỉ 0,65 s · ghi chú gốc: *Trở về thực tại*) -> `voice/locked-2026-12-27/NGUOI_DAN/T215.01.02_NGUOI_DAN_ab492e36295e.wav`
```text
Rồi họ trở về chỗ nghỉ. Cố tỏ ra như chẳng có chuyện gì xảy ra. Nhưng cả hai đều hiểu.
```

**`T215.01.03`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[flatly]` · ghi chú gốc: *Trở về thực tại*) -> `voice/locked-2026-12-27/NGUOI_DAN/T215.01.03_NGUOI_DAN_175f8028dcad.wav`
```text
[flatly] Từ giây phút ấy, mọi chuyện đã khác.
```

**`T215.02`** (`NGƯỜI DẪN` · nghỉ 0,75 s · ghi chú gốc: *Chuyến xe trở về*) -> `voice/locked-2026-12-27/NGUOI_DAN/T215.02_NGUOI_DAN_f5f9563b1527.wav`
```text
Chiều xuống, chiếc ô tô đưa ba người trở về Hà Nội. Bà Hội vui vẻ kể chuyện phong cảnh. Còn Huyền chỉ lặng lẽ nhìn qua cửa kính.
```

**`T215.02.01`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[quietly]` · ghi chú gốc: *Chuyến xe trở về*) -> `voice/locked-2026-12-27/NGUOI_DAN/T215.02.01_NGUOI_DAN_e3d935255cc4.wav`
```text
Phía trước, Tân thỉnh thoảng nhìn vào gương chiếu hậu. Mỗi lần ánh mắt chạm nhau. Cả hai lại vội nhìn đi nơi khác.
```

**`T215.02.02`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[dryly]` · ghi chú gốc: *Chuyến xe trở về*) -> `voice/locked-2026-12-27/NGUOI_DAN/T215.02.02_NGUOI_DAN_0d7e5185aa95.wav`
```text
[dryly] Chuyến đi kết thúc đúng như sếp Kim mong đợi. Bà Hội bình an. Huyền trở về nguyên vẹn.
```

**`T215.02.03`** (`NGƯỜI DẪN` · nghỉ 0,75 s · ghi chú gốc: *Chuyến xe trở về*) -> `voice/locked-2026-12-27/NGUOI_DAN/T215.02.03_NGUOI_DAN_1b9ec6029353.wav`
```text
Mọi chuyện tưởng chừng chẳng có gì thay đổi. Chỉ tiếc rằng, lúc rời Hà Nội. Huyền mang theo một trái tim còn do dự.
```

**`T215.02.04`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[low, steady]` · ghi chú gốc: *Chuyến xe trở về*) -> `voice/locked-2026-12-27/NGUOI_DAN/T215.02.04_NGUOI_DAN_9e5c54431f3b.wav`
```text
Nhưng khi trở về… cô đã mang theo một bí mật mà chồng mình không hề hay biết.
```

**`T216`** (`NGƯỜI DẪN` · nghỉ 0,55 s · `[low tone]` · ghi chú gốc: *Những chuyến xe đêm*) -> `voice/locked-2026-12-27/NGUOI_DAN/T216_NGUOI_DAN_8837fb7b850e.wav`
```text
Sau chuyến đi Lạng Sơn, có một chuyện khá lạ. Chiếc ô tô của Tân thường xuyên rời Hà Nội vào lúc đêm khuya. Nhưng những chuyến đi ấy chẳng có điểm đến nào rõ ràng. Hắn chỉ lái chừng năm cây số. Rồi dừng lại bên một con đường vắng. Giữa cánh đồng mênh mông.
```

**`T216.001`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[low tone]` · ghi chú gốc: *Cây gạo dưới trăng*) -> `voice/locked-2026-12-27/NGUOI_DAN/T216.001_NGUOI_DAN_a4b63d4de7c7.wav`
```text
[low tone] Ở đó có một cây gạo già đứng lặng dưới ánh trăng. Xung quanh chẳng có nhà cửa. Chỉ có tiếng dế rả rích và gió thổi qua đồng lúa. Đêm nào cũng vậy, khi động cơ vừa tắt. Một ngọn đèn xanh nhỏ lại sáng lên trong xe. Nhưng Tân không đi một mình.
```

**`T216.002`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[quietly] → [measured] → [low, steady]` · ghi chú gốc: *Dấu son đỏ*) -> `voice/locked-2026-12-27/NGUOI_DAN/T216.002_NGUOI_DAN_29fce204aa9f.wav`
```text
[quietly] Dưới ánh đèn xanh mờ, một bàn tay phụ nữ khẽ đặt lên thành ghế. Rồi một tiếng cười rất nhỏ vang lên. [measured] Tân nghiêng người sang bên cạnh. Trên ve áo vét trắng của hắn. Chẳng biết từ lúc nào đã xuất hiện một vệt son đỏ. [low, steady] Màu son ấy, nếu sếp Kim trông thấy. Có lẽ ông sẽ nhận ra ngay. Bởi đó chính là màu son Huyền vẫn thường dùng.
```

**`T216.003`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[low tone]` · ghi chú gốc: *Sau lớp kính mờ*) -> `voice/locked-2026-12-27/NGUOI_DAN/T216.003_NGUOI_DAN_1740a6e2456c.wav`
```text
[low tone] Huyền ngồi sát bên Tân. Mái tóc đen dài buông xuống một bên vai. Dưới ánh đèn xanh, gương mặt cô vừa quen thuộc.
```

**`T216.003.01`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[low tone]` · ghi chú gốc: *Sau lớp kính mờ*) -> `voice/locked-2026-12-27/NGUOI_DAN/T216.003.01_NGUOI_DAN_2f0764362f3c.wav`
```text
[low tone] Vừa có gì đó khác hẳn người vợ đoan trang thường xuất hiện bên cạnh Kim. Tân kéo cô lại gần. Huyền vòng tay qua cổ hắn.
```

**`T216.003.02`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[quietly]` · ghi chú gốc: *Sau lớp kính mờ*) -> `voice/locked-2026-12-27/NGUOI_DAN/T216.003.02_NGUOI_DAN_2e0852ff11bf.wav`
```text
Màu son đỏ lại in thêm một vệt trên áo vét trắng. Tiếng vải lụa khẽ sột soạt… hòa cùng tiếng gió ngoài đồng.
```

**`T216.003.03`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[low tone]` · ghi chú gốc: *Sau lớp kính mờ*) -> `voice/locked-2026-12-27/NGUOI_DAN/T216.003.03_NGUOI_DAN_aca164efec49.wav`
```text
Ngoài kia, cây gạo vẫn đứng im dưới trăng. Còn trong chiếc xe nhỏ, những lời thì thầm dần lắng xuống. Trên cửa kính, một lớp hơi nước mỏng dần phủ kín.
```

**`T216.003.04`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[low tone]` · ghi chú gốc: *Sau lớp kính mờ*) -> `voice/locked-2026-12-27/NGUOI_DAN/T216.003.04_NGUOI_DAN_a63061d4b6f0.wav`
```text
Che khuất ánh đèn xanh… và những bóng người phía trong.
```

**`T216.005`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[measured]` · ghi chú gốc: *Những cái cớ*) -> `voice/locked-2026-12-27/NGUOI_DAN/T216.005_NGUOI_DAN_a72f4d777535.wav`
```text
[measured] Những đêm Kim đi vắng đến khuya. Có khi sang nhà chú tiêm thuốc. Huyền lại lấy cớ đi xem hát hoặc thăm bạn.
```

**`T216.005.01`** (`NGƯỜI DẪN` · nghỉ 0,65 s · ghi chú gốc: *Những cái cớ*) -> `voice/locked-2026-12-27/NGUOI_DAN/T216.005.01_NGUOI_DAN_ae0d3689a89f.wav`
```text
Cô bước ra khỏi nhà như mọi lần. Rồi lặng lẽ lên chiếc xe Tân đang đợi ở đầu phố. Kim vốn tự hào có một người vợ tân thời.
```

**`T216.005.02`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[dryly] → [sober]` · ghi chú gốc: *Những cái cớ*) -> `voice/locked-2026-12-27/NGUOI_DAN/T216.005.02_NGUOI_DAN_c0cb99772858.wav`
```text
[dryly] Ông không thích quản thúc. Cũng chẳng mấy khi hỏi vợ đi đâu, gặp ai. [sober] Thành thử, người cần đề phòng nhất lại chính là người chẳng đề phòng điều gì.
```

**`T217`** (`TÂN` · nghỉ 0,65 s · `[smooth]` · ghi chú gốc: *Hứa, giọng dịu dàng*) -> `voice/locked-2026-12-27/TAN/T217_TAN_68b66d2b816b.wav`
```text
[smooth] Anh sắp sang Pháp. Em chờ anh… rồi mình đi cùng nhau.
```

**`T218`** (`HUYỀN` · nghỉ 0,55 s · `[guarded] → [low, steady]` · ghi chú gốc: *Dò hỏi, có chút bất an*) -> `voice/locked-2026-12-27/HUYEN/T218_HUYEN_8105b01a414c.wav`
```text
[guarded] Anh vừa nói hôn nhân làm hại ái tình, không bao giờ lấy vợ nữa. [low, steady] Giờ anh hứa đưa em đi cùng, là thật, hay chỉ hứa trong chiếc xe này, khi trời tối và không ai nhìn thấy?
```

**`T219`** (`TÂN` · nghỉ 0,65 s · `[smooth] → [icy]` · ghi chú gốc: *Quả quyết*) -> `voice/locked-2026-12-27/TAN/T219_TAN_6e0608754039.wav`
```text
[smooth] Anh không hứa hôn nhân. Anh hứa một chuyến đi. Chờ anh thu xếp xong, anh sẽ đón em. [icy] Thế đã đủ thật chưa?
```

**`T219.01`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[wryly]` · ghi chú gốc: *Lời hứa khéo léo*) -> `voice/locked-2026-12-27/NGUOI_DAN/T219.01_NGUOI_DAN_1bd0584fbb69.wav`
```text
[wryly] Nghe thì quả là một lời hứa có đầu có đuôi. Nhưng ngẫm kỹ mới thấy, Tân khéo thật. Huyền hỏi về tương lai của hai người.
```

**`T219.01.01`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[sober]` · ghi chú gốc: *Lời hứa khéo léo*) -> `voice/locked-2026-12-27/NGUOI_DAN/T219.01.01_NGUOI_DAN_9dbfd93d9c00.wav`
```text
[wryly] Hắn lại chỉ hứa một chuyến đi… Cô muốn biết mình có được yêu thương lâu dài hay không. Hắn lại chỉ hứa một chuyến đi không ngày, không nơi, không giờ.
```

**`T219.01.02`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[quietly]` · ghi chú gốc: *Lời hứa khéo léo*) -> `voice/locked-2026-12-27/NGUOI_DAN/T219.01.02_NGUOI_DAN_7d8db2a1d4a9.wav`
```text
Một người hỏi chuyện cả đời. Một người chỉ trả lời chuyện lên đường. Vậy mà giữa lúc trái tim đang say mê.
```

**`T219.01.03`** (`NGƯỜI DẪN` · nghỉ 0,75 s · ghi chú gốc: *Lời hứa khéo léo*) -> `voice/locked-2026-12-27/NGUOI_DAN/T219.01.03_NGUOI_DAN_10f82141d755.wav`
```text
Đôi khi chỉ một lời hứa có vẻ chắc chắn cũng đủ khiến người ta tự thuyết phục mình.
```

**`T219.02`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[sober]` · ghi chú gốc: *Lời bình*) -> `voice/locked-2026-12-27/NGUOI_DAN/T219.02_NGUOI_DAN_e213fc1efe4b.wav`
```text
[sober] Nói cho công bằng. Ngoại tình vẫn là ngoại tình. Chẳng có nỗi niềm nào biến điều sai thành đúng.
```

**`T219.02.01`** (`NGƯỜI DẪN` · nghỉ 0,75 s · ghi chú gốc: *Lời bình*) -> `voice/locked-2026-12-27/NGUOI_DAN/T219.02.01_NGUOI_DAN_83520fc2f4e6.wav`
```text
Nhưng muốn hiểu vì sao cô đi đến bước đường này. Cũng phải nhìn lại cuộc hôn nhân của cô. Kim cho vợ tiền bạc, danh phận và những cuộc vui.
```

**`T219.02.02`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[quietly]` · ghi chú gốc: *Lời bình*) -> `voice/locked-2026-12-27/NGUOI_DAN/T219.02.02_NGUOI_DAN_cf77c150af02.wav`
```text
Nhưng lại chẳng mấy khi để tâm đến những điều cô thực sự mong muốn. Ông thích đem vẻ đẹp của vợ ra khoe với bạn bè. Thích nhìn người khác ngưỡng mộ mình có một người vợ hấp dẫn.
```

**`T219.02.03`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[thoughtful] → [measured]` · ghi chú gốc: *Lời bình*) -> `voice/locked-2026-12-27/NGUOI_DAN/T219.02.03_NGUOI_DAN_c27013e155c1.wav`
```text
[thoughtful] Để rồi chính ông lại vô tư đẩy Huyền đến gần Tân. Một người đàn ông biết nói những lời mà cô đã mong được nghe từ lâu. [measured] Kim muốn vợ biết cười duyên.
```

**`T219.02.04`** (`NGƯỜI DẪN` · nghỉ 0,75 s · ghi chú gốc: *Lời bình*) -> `voice/locked-2026-12-27/NGUOI_DAN/T219.02.04_NGUOI_DAN_94defef525f8.wav`
```text
Biết chiều lòng khách. Biết khiến đàn ông lưu luyến. Nhưng ông lại tin rằng trái tim cô sẽ chẳng vì thế mà rung động.
```

**`T219.02.05`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[dryly] → [flatly]` · ghi chú gốc: *Lời bình*) -> `voice/locked-2026-12-27/NGUOI_DAN/T219.02.05_NGUOI_DAN_daab4ce0535b.wav`
```text
[dryly] Khác nào bảo một người cứ đứng giữa trời mưa. Để mặc nước đổ xuống đầu. [flatly] Nhưng nhất định không được ướt.
```

**`T220`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[quietly]` · ghi chú gốc: *Trên đường về*) -> `voice/locked-2026-12-27/NGUOI_DAN/T220_NGUOI_DAN_0026a7e51a1b.wav`
```text
Chiếc xe lại lăn bánh về Hà Nội. Huyền ngồi im bên cửa kính. Mái tóc rối.
```

**`T220.01`** (`NGƯỜI DẪN` · nghỉ 0,85 s · ghi chú gốc: *Trên đường về*) -> `voice/locked-2026-12-27/NGUOI_DAN/T220.01_NGUOI_DAN_102970a3f29d.wav`
```text
Màu son đã phai một nửa. Cô khẽ kéo lại tà áo dài. Lòng ngổn ngang những cảm xúc khó gọi thành tên.
```

**`T220.02`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[thoughtful] → [quietly]` · ghi chú gốc: *Trên đường về*) -> `voice/locked-2026-12-27/NGUOI_DAN/T220.02_NGUOI_DAN_e51b5e54bfbf.wav`
```text
[thoughtful] Những phút gần gũi vừa qua khiến cô tin rằng mình đang được yêu. [quietly] Nhưng khi màn đêm dần lùi lại phía sau. Một câu hỏi cứ trở đi trở lại trong đầu.
```

**`T220.03`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[hesitant]` · ghi chú gốc: *Trên đường về*) -> `voice/locked-2026-12-27/NGUOI_DAN/T220.03_NGUOI_DAN_da4128cdccac.wav`
```text
[hesitant] Liệu Tân có thật lòng với cô… hay tất cả những lời ngọt ngào ấy cũng sẽ tan biến khi hắn rời khỏi Hà Nội?
```

**`T220.03.901`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[flatly]` · ghi chú gốc: *CH-9 tả cảnh*) -> `voice/locked-2026-12-27/NGUOI_DAN/T220.03.901_NGUOI_DAN_c462d1b8c93e.wav`
```text
[flatly] Xe đưa Huyền về cổng nhà Kim. Trời đã sáng dần.
```

### `SC-12` — Người chồng đã biết · `T222.01.901–T241.06.03` [NO-HUMOR ZONE]
**Cổng ngữ cảnh 5 lớp (`voice-director`):**
- *1. Không gian & mic:* Phòng khách nhà Kim vắng người hầu (rộng mà lạnh đặc, uy hiếp) → phòng ngủ im lặng viết giấy thú tội (`T233–T241.06.03`, sát mặt).
- *2. Thể loại / Safe zone:* **`[NO-HUMOR ZONE]` TOÀN CẢNH** (0 hài/cười/mỉa, 0 `[sad]` bề mặt!). Cú đánh `T233` đọc phẳng lạnh.
- *3. Tâm lý, muốn/giấu & arc:* Kim găm lạnh không gào thét (`[icy]`, `[low, threatening]`, `[clipped]`); Huyền từ chống cự yếu ớt (`T232`) gãy xuống quỳ xin rỗng (`T236`, `T241`) vì sợ nhục cho cha mẹ.
- *4. POV / trích lời trực tiếp:* Người kể tuyệt đối tiết chế — để tờ giấy thú tội và sự im lặng tự bóp nghẹt.
- *5. Bàn giao `06`/`06b` & `stability`:* **0 score cả cảnh**; `T233` `intentional silence` tuyệt đối (khớp `06b`); bút chì `SFX-142`, giấy `SFX-104`; target **`stability=0.60`** (Kim `T229.01/T237/T241.05.05=0.64–0.65`, Huyền `T236=0.38`).
- **Diễn xuất:** Đều, lạnh, sắc ở bằng chứng địa danh Pháp; lắng nặng ở kết cảnh. *(Cấm lặp: CẤM tag cười/mỉa; không la hét quá mức mất kiểm soát ở Kim — lạnh sắc đau hơn.)*
- **Âm thanh / nhịp cảnh:** Room tone lạnh, tiếng thư giấy mở, đồng hồ tích tắc, không nhạc ồn.

**`T222.01.901`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[icy]` · ghi chú gốc: *CH-9 tả cảnh*) -> `voice/locked-2026-12-27/NGUOI_DAN/T222.01.901_NGUOI_DAN_b9e6bcc16cf7.wav`
```text
[icy] Kim khoanh tay đứng nghiêm trong phòng, nhìn Huyền rất lâu.
```

**`T222.01`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[measured] → [low, steady]` · ghi chú gốc: *Đã biết*) -> `voice/locked-2026-12-27/NGUOI_DAN/T222.01_NGUOI_DAN_e3357602e947.wav`
```text
[measured] Chiều hôm ấy, Kim cho người hầu lui hết. Trong phòng khách chỉ còn hai vợ chồng. Ông không nổi giận. Cũng chẳng lớn tiếng. Chỉ ngồi nhìn Huyền rất lâu. [steady] Rồi bất ngờ hỏi một câu về hạnh phúc của người đàn bà văn minh. Một câu hỏi nghe qua tưởng như bình thường… nhưng với Huyền, đó là khởi đầu của một cơn ác mộng.
```

**`T223`** (`KIM` · nghỉ 0,65 s · `[icy]` · ghi chú gốc: *Hỏi*) -> `voice/locked-2026-12-27/KIM/T223_KIM_56499f00104b.wav`
```text
[icy] Hạnh phúc của một người đàn bà ở thời buổi văn minh này là thế nào… Huyền có biết không?
```

**`T224`** (`NGƯỜI DẪN` · nghỉ 0,65 s · ghi chú gốc: *Giật mình*) -> `voice/locked-2026-12-27/NGUOI_DAN/T224_NGUOI_DAN_29ca42a1c633.wav`
```text
Huyền giật mình. Cô lúng túng. Muốn đáp ngay mà không đáp ngay được. Vẻ sợ hãi lộ ra nét mặt. Kim nhìn thấy. Ông cười nhạt.
```

**`T228`** (`KIM` · nghỉ 0,55 s · `[icy] → [clipped]` · ghi chú gốc: *Cười nhạt*) -> `voice/locked-2026-12-27/KIM/T228_KIM_28abf852ac0b.wav`
```text
[icy] Huyền không trả lời được à? Để anh nói hộ nhé. Hạnh phúc của một người đàn bà văn minh là có một người chồng có tiền của. Có danh giá. Yêu chiều mình hết sức. [clipped] Để rồi cho chồng mọc sừng.
```

**`T229`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[low tone]` · ghi chú gốc: *Lạnh giá*) -> `voice/locked-2026-12-27/NGUOI_DAN/T229_NGUOI_DAN_6c29f06f02c8.wav`
```text
Huyền lạnh giá cả người. Cô cúi mặt xuống. Y như thú tội. Nhà hôm ấy vắng. Người hầu đã bị Kim sai đi hết. Không còn ai để cô cầu cứu.
```

**`T229.01`** (`KIM` · nghỉ 0,55 s · `[low, threatening] → [clipped]` · ghi chú gốc: *Kết tội*) -> `voice/locked-2026-12-27/KIM/T229.01_KIM_8e06efa53013.wav`
```text
[low, threatening] Đồ khốn nạn. Thú tội đi. Mày đi ngủ lang với thằng Tân đã bao nhiêu lần rồi? [clipped] Tao ăn ở với mày như thế. Tao đã có lỗi gì với mày chưa. Mà mày lừa dối tao như thế?
```

**`T230`** (`HUYỀN` · nghỉ 0,55 s · `[guarded]` · ghi chú gốc: *Chối*) -> `voice/locked-2026-12-27/HUYEN/T230_HUYEN_8c4df619ea7e.wav`
```text
[guarded] Ai bảo cậu thế?
```

**`T230.005`** (`KIM` · nghỉ 0,65 s · `[icy] → [measured] → [clipped]` · ghi chú gốc: *Chứng cứ*) -> `voice/locked-2026-12-27/KIM/T230.005_KIM_2c0772eba865.wav`
```text
[icy] Ai bảo tao, mày không cần biết. Thứ bảy tuần trước, mày nói đi mua khuy áo. [measured] Nhưng bảy giờ rưỡi, người ta thấy mày lên xe Tân ở vườn hoa Pôn Be. Hai đứa phóng qua cầu Sông Cái. Chín giờ, nó thả mày ở vườn hoa Hàng Đậu. Mày thuê xe tay về trước. Nửa giờ sau, Tân mới đến rủ tao đi đánh mạt chược. [clipped] Có không?
```

**`T230.01`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[quietly] → [steady]` · ghi chú gốc: *Không sai một ly*) -> `voice/locked-2026-12-27/NGUOI_DAN/T230.01_NGUOI_DAN_e7cd40d8c5a5.wav`
```text
Huyền tái mặt. Từng giờ. Từng địa điểm. Kim đều nói đúng. [steady] Cô cứ tưởng những cuộc hẹn ấy đã được che giấu kín đáo. Nào ngờ chồng mình biết cả chuyện cô lên xe ở đâu. Xuống xe lúc nào. Nhưng ai đã báo cho Kim biết? Huyền không biết. Và Kim cũng chẳng chịu tiết lộ. Cô chưa kịp nghĩ thêm thì chồng đã tiếp tục kể ra một cuộc hẹn khác.
```

**`T231`** (`KIM` · nghỉ 0,65 s · `[low, threatening] → [icy]` · ghi chú gốc: *Chứng cứ hai*) -> `voice/locked-2026-12-27/KIM/T231_KIM_e2d4130821ac.wav`
```text
[low, threatening] Chưa hết. Tối thứ năm, nó lại đón mày ở Đài Trận Vong chiến sĩ. Rồi đưa mày về phía Kim Liên. Sau đó thả mày ở nhà Đấu Xảo Mô-rít Lông. Mày còn muốn tao kể tiếp không? [icy] Cái xe hơi của nó chính là một cái nhà săm. Từ xưa đến nay, mày đã ngủ lang với nó ít nhất vài ba chục lần. Đáng mặt phụ nữ tân tiến lắm.
```

**`T232`** (`HUYỀN` · nghỉ 0,55 s · `[guarded] → [clipped]` · ghi chú gốc: *Đổ lỗi*) -> `voice/locked-2026-12-27/HUYEN/T232_HUYEN_058c22309515.wav`
```text
[guarded] Cậu đừng ghen bóng gió như thế. Cậu kéo ghế đặt tôi ngồi sát Tân. Dặn tôi cười, rót rượu, tiếp cho mặn mà. [clipped] Nếu tôi đi chơi với Tân là tại cậu bắt buộc tôi. Cái ấy không phải tự tôi. Nói thí dụ tôi có ngoại tình nữa… thì cũng tại cậu.
```

**`T233`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[flatly] → [quietly] → [low, steady]` · ghi chú gốc: *Bất tỉnh*) -> `voice/locked-2026-12-27/NGUOI_DAN/T233_NGUOI_DAN_f426fba88049.wav`
```text
[flatly] Huyền chưa kịp nói hết câu thì Kim đánh cô. Cô ngã xuống và bất tỉnh. Khi mở mắt, Huyền đã nằm trên giường. Một bên mặt đau nhức. Căn phòng im lặng đến lạ. Kim ngồi bên cạnh. Cúi đầu viết gì đó bằng bút chì trên tờ giấy trắng. Ông không nhìn vợ. [steady] Và chính sự bình thản ấy khiến Huyền càng thêm sợ hãi.
```

**`T234`** (`KIM` · nghỉ 0,65 s · `[quietly, bitter] → [low, threatening]` · ghi chú gốc: *Bài học*) -> `voice/locked-2026-12-27/KIM/T234_KIM_d9def4ac00e5.wav`
```text
[quietly, bitter] Thật là một bài học cho bọn đàn ông ngu dại, quá tin vợ. Trong số ấy có tao. Tao cũng là thằng khốn nạn. [low, threatening] Nhưng tao yêu quý mày mà mắc tiếng khốn nạn. Thì đó không phải cớ cho mày lừa tao. Đi ngủ với một thằng khốn nạn khác.
```

**`T234.01`** (`NGƯỜI DẪN` · nghỉ 0,65 s · ghi chú gốc: *Quỳ xin*) -> `voice/locked-2026-12-27/NGUOI_DAN/T234.01_NGUOI_DAN_ab278d2e8ab8.wav`
```text
Huyền hiểu rằng chối cãi lúc này chỉ khiến mọi chuyện tồi tệ hơn. Cô gượng ngồi dậy. Rồi quỳ xuống trước mặt chồng. Người đàn bà từng được Kim nâng niu. Đưa đi dự tiệc. Khoe với bạn bè. Giờ chắp hai tay van xin trong nước mắt.
```

**`T236`** (`HUYỀN` · nghỉ 0,65 s · `[quietly, weary]` · ghi chú gốc: *Xin tha*) -> `voice/locked-2026-12-27/HUYEN/T236_HUYEN_31f65c823133.wav`
```text
[quietly, weary] Em lạy anh nghìn lạy… Em quả là đứa khốn nạn. Xin anh tha thứ cho.
```

**`T237`** (`KIM` · nghỉ 0,65 s · `[icy] → [low, threatening]` · ghi chú gốc: *Ly dị*) -> `voice/locked-2026-12-27/KIM/T237_KIM_1d442873a336.wav`
```text
[icy] Được lắm. Biết điều lắm. Thế nào, ly dị nhé? Để tao dắt mày về nhà. Cho bố mẹ mày nghe những chuyện đê nhục của mày. Rồi dắt mày đến tòa. Cho mày nhận tội trước mặt quan tòa. [low, threatening] Rồi mày muốn lấy đứa nào thì lấy. Đi theo thằng nào thì theo.
```

**`T237.005`** (`HUYỀN` · nghỉ 0,55 s · `[low tone]` · ghi chú gốc: *Không ly dị*) -> `voice/locked-2026-12-27/HUYEN/T237.005_HUYEN_1e6840e2a1c2.wav`
```text
[low tone] Không… không ly dị.
```

**`T237.01`** (`NGƯỜI DẪN` · nghỉ 0,65 s · ghi chú gốc: *Sợ bố mẹ nhục*) -> `voice/locked-2026-12-27/NGUOI_DAN/T237.01_NGUOI_DAN_2b7af2ccfa46.wav`
```text
Điều khiến Huyền kinh hãi nhất lúc này không chỉ là mất chồng. Cô còn nghĩ đến cha mẹ. Đến danh dự gia đình.
```

**`T237.01.01`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[quietly]` · ghi chú gốc: *Sợ bố mẹ nhục*) -> `voice/locked-2026-12-27/NGUOI_DAN/T237.01.01_NGUOI_DAN_112e2fa3833d.wav`
```text
Đến những lời đàm tiếu nếu chuyện ngoại tình bị đưa ra trước tòa. Huyền chắp tay như đứng trước tượng Phật. Khóc lóc nhận mình đã hiểu sai hai chữ văn minh, xã giao.
```

**`T237.01.02`** (`NGƯỜI DẪN` · nghỉ 0,65 s · ghi chú gốc: *Sợ bố mẹ nhục*) -> `voice/locked-2026-12-27/NGUOI_DAN/T237.01.02_NGUOI_DAN_b9a93d2d0408.wav`
```text
Cô xin Kim thương lấy một người đàn bà nhẹ dạ, đã biết ăn năn. Nhưng Kim không định tha thứ dễ dàng.
```

**`T238`** (`KIM` · nghỉ 0,75 s · `[icy]` · ghi chú gốc: *Hình phạt*) -> `voice/locked-2026-12-27/KIM/T238_KIM_ea69ed7a3588.wav`
```text
[icy] Tôi xin cô giữ kín cái sự sỉ nhục cho tôi. Và cho bà. Nhất là cho bà.
```

**`T238.01`** (`KIM` · nghỉ 0,75 s · `[low, threatening]` · ghi chú gốc: *Hình phạt*) -> `voice/locked-2026-12-27/KIM/T238.01_KIM_9649a3d999b5.wav`
```text
[low, threatening] Từ đây trở đi sẽ là một cuộc đời khổ nhục. Bà sẽ được coi như đứa con đòi, con sen. Bà sẽ không còn một chút quyền hành gì của người vợ nữa.
```

**`T238.02`** (`KIM` · nghỉ 0,75 s · `[icy]` · ghi chú gốc: *Hình phạt*) -> `voice/locked-2026-12-27/KIM/T238.02_KIM_9d82ab63df9c.wav`
```text
[icy] Tôi có thể kính trọng một con nhà thổ ở ngõ Yên Thái. Nhưng tôi không kính trọng bà được. Không muốn ly dị thì cúi đầu trước những lời giao hẹn ấy.
```

**`T241`** (`HUYỀN` · nghỉ 0,65 s · `[quietly, weary]` · ghi chú gốc: *Chịu phạt*) -> `voice/locked-2026-12-27/HUYEN/T241_HUYEN_3f3eed747b45.wav`
```text
[quietly, weary] Vâng. Xin vâng. Tội của em đã như thế. Hình phạt nào, cách xỉ vả nào… em cũng cắn răng mà chịu.
```

**`T241.01`** (`KIM` · nghỉ 0,65 s · `[clipped]` · ghi chú gốc: *Giấy thú tội*) -> `voice/locked-2026-12-27/KIM/T241.01_KIM_d69c2f16f71f.wav`
```text
[clipped] Đọc xong rồi chép đúng nguyên văn ra tờ giấy khác. Ký tên xuống dưới. Ít ra cũng phải có tang chứng. Tôi không thích khẩu thuyết vô bằng.
```

**`T241.02`** (`NGƯỜI DẪN` · nghỉ 0,75 s · ghi chú gốc: *Đọc giấy*) -> `voice/locked-2026-12-27/NGUOI_DAN/T241.02_NGUOI_DAN_3bce0ee61087.wav`
```text
Huyền cầm tờ giấy lên đọc. Trong đó viết rằng cô đã nhiều lần ngoại tình với Tân. Đã đem tiền của chồng cùng nhân tình tiêu hoang.
```

**`T241.02.01`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[quietly]` · ghi chú gốc: *Đọc giấy*) -> `voice/locked-2026-12-27/NGUOI_DAN/T241.02.01_NGUOI_DAN_531b90c527ba.wav`
```text
Rằng chồng muốn ly dị nhưng cô không chịu. Và rằng cô tự nguyện từ bỏ mọi quyền lợi của người vợ chính thất. Cuối cùng, tờ giấy còn ghi rõ.
```

**`T241.02.02`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[flatly]` · ghi chú gốc: *Đọc giấy*) -> `voice/locked-2026-12-27/NGUOI_DAN/T241.02.02_NGUOI_DAN_1df13fec6d2e.wav`
```text
[flatly] Tất cả đều do cô tự nguyện. Không hề bị chồng ép buộc. Huyền đọc đến đó thì khựng lại.
```

**`T241.02.03`** (`NGƯỜI DẪN` · nghỉ 0,75 s · ghi chú gốc: *Đọc giấy*) -> `voice/locked-2026-12-27/NGUOI_DAN/T241.02.03_NGUOI_DAN_e6f9de24cb95.wav`
```text
Có những tội cô đã phạm. Nhưng cũng có những điều cô chưa từng làm.
```

**`T241.03`** (`HUYỀN` · nghỉ 0,55 s · `[quietly, trembling]` · ghi chú gốc: *Vu oan*) -> `voice/locked-2026-12-27/HUYEN/T241.03_HUYEN_408569e5fc33.wav`
```text
[quietly, trembling] Em xin anh đừng bắt viết khoản tiêu phí tiền của anh… đó là lời vu oan.
```

**`T241.04`** (`KIM` · nghỉ 0,65 s · `[low, threatening]` · ghi chú gốc: *Không sửa*) -> `voice/locked-2026-12-27/KIM/T241.04_KIM_81c57f0a4baa.wav`
```text
[low, threatening] Phải viết. Đúng như thế. Không sai một chữ. Ít ra tôi cũng phải có một thứ khí giới đối phó với kẻ quyến rũ vợ tôi. Bà không muốn viết thì thôi.
```

**`T241.05`** (`NGƯỜI DẪN` · nghỉ 0,85 s · ghi chú gốc: *Chép như máy*) -> `voice/locked-2026-12-27/NGUOI_DAN/T241.05_NGUOI_DAN_e14f36780895.wav`
```text
Huyền nhìn tờ giấy rất lâu. Cô muốn cãi. Nhưng chỉ cần nghĩ đến chuyện ly dị.
```

**`T241.05.01`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[quietly]` · ghi chú gốc: *Chép như máy*) -> `voice/locked-2026-12-27/NGUOI_DAN/T241.05.01_NGUOI_DAN_f56f21e21b8b.wav`
```text
Đến cảnh bố mẹ phải nghe những lời nhục nhã trước thiên hạ. Cô lại không còn đủ can đảm. Bàn tay run rẩy cầm lấy bút.
```

**`T241.05.02`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[flatly]` · ghi chú gốc: *Chép như máy*) -> `voice/locked-2026-12-27/NGUOI_DAN/T241.05.02_NGUOI_DAN_d128ba32817f.wav`
```text
[flatly] Từng dòng chữ hiện ra trên trang giấy. Chính tay cô đang chép lại những lời buộc tội mình. Kể cả điều cô vừa khẳng định là vu oan.
```

**`T241.05.03`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[steady] → [low, steady]` · ghi chú gốc: *Chép như máy*) -> `voice/locked-2026-12-27/NGUOI_DAN/T241.05.03_NGUOI_DAN_b3af07b5f07e.wav`
```text
[steady] Cô ký tên, rồi điểm chỉ. Kim nhận lấy, gấp lại, cất vào túi áo. [steady] Từ giây phút ấy, ông không chỉ giữ một lời thú tội.
```

**`T241.05.04`** (`NGƯỜI DẪN` · nghỉ 0,85 s · ghi chú gốc: *Chép như máy*) -> `voice/locked-2026-12-27/NGUOI_DAN/T241.05.04_NGUOI_DAN_b2557e5c53cb.wav`
```text
Ông còn giữ trong tay thứ có thể khiến Huyền phải cúi đầu mỗi khi muốn phản kháng. Kim đứng dậy, lấy mũ. Trước khi ra khỏi phòng, ông chỉ nói một câu.
```

**`T241.05.05`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[icy]` · ghi chú gốc: *Chép như máy* · trích lời trực tiếp Kim) -> `voice/locked-2026-12-27/NGUOI_DAN/T241.05.05_NGUOI_DAN_4352efa4bb93.wav`
```text
[icy] Cảm ơn bà. Từ bây giờ bà sẽ sống một cuộc đời khác.
```

**`T241.06`** (`NGƯỜI DẪN` · nghỉ 1,40 s · `[tired, flat]` · ghi chú gốc: *Mười ngày*) -> `voice/locked-2026-12-27/NGUOI_DAN/T241.06_NGUOI_DAN_43b46381c59c.wav`
```text
[tired, flat] Suốt mười ngày sau đó, Huyền nằm liệt trên giường. Không phải vì cơn bệnh thông thường… mà bởi tinh thần cô đã suy sụp đến mức chẳng còn thiết làm gì.
```

**`T241.06.01`** (`NGƯỜI DẪN` · nghỉ 1,40 s · ghi chú gốc: *Mười ngày*) -> `voice/locked-2026-12-27/NGUOI_DAN/T241.06.01_NGUOI_DAN_6e432b804cde.wav`
```text
Kim vẫn đi về đều đặn. Trước mặt người hầu, ông hỏi vợ vài câu lấy lệ. Nhưng khi chỉ còn hai người, ông không nói với cô lấy nửa lời.
```

**`T241.06.02`** (`NGƯỜI DẪN` · nghỉ 1,40 s · `[hollow]` · ghi chú gốc: *Mười ngày*) -> `voice/locked-2026-12-27/NGUOI_DAN/T241.06.02_NGUOI_DAN_05148e402965.wav`
```text
[hollow] Huyền nằm quay mặt vào chăn. Khóc hết ngày này sang ngày khác. Cô đã sai khi phản bội chồng.
```

**`T241.06.03`** (`NGƯỜI DẪN` · nghỉ 1,40 s · `[low, steady]` · ghi chú gốc: *Mười ngày*) -> `voice/locked-2026-12-27/NGUOI_DAN/T241.06.03_NGUOI_DAN_a54ef85398ba.wav`
```text
[steady] Nhưng cái giá phải trả không chỉ là mất mát tình yêu hay danh dự. Một cuộc đời khổ nhục mà Kim vừa tuyên bố… giờ mới thực sự bắt đầu.
```

### `SC-13` — Người tình không muốn cưới · `T242–T247.05.03`
**Cổng ngữ cảnh 5 lớp (`voice-director`):**
- *1. Không gian & mic:* Xó bếp ẩm đèn dầu (`T242–T242.02.02`, mệt nặng) → sảnh cẩm thạch biệt thự Tân (`T242.03–T245.01`) → sân ga đông nghịt & toa hạng tư ồn ray (`T247.02–T247.05.03`).
- *2. Thể loại / Safe zone:* Nghiêm lạnh chủ đạo; mỉa cay đắng rất gọn chỉ hướng về sự trơ trẽn của Tân ở cuộc thi sắc đẹp (`T246.03–T246.04`).
- *3. Tâm lý, muốn/giấu & arc:* Huyền từ tuyệt vọng nương nhờ (`T242.04`) bừng tỉnh ném nhẫn giữ phẩm giá (`T245.01`), rồi lạnh lùng dứt áo tự đi tìm sự thật; Tân trơn tru vô trách nhiệm.
- *4. POV / trích lời trực tiếp:* Người kể chuyển từ mệt mỏi đều đặn sang dứt khoát lúc tàu lăn bánh.
- *5. Bàn giao `06`/`06b` & `stability`:* `BGM-46` violon *worldized* ở `KF03`, nhẫn rơi `SFX-101`, xé báo `SFX-118`, tàu `SFX-100`/`SFX-115`; target `stability=0.54` (`T242.04=0.44`, `T245.02–03=0.58–0.60`).
- **Diễn xuất:** Nhịp vừa và trầm; phân biệt rõ tông xó bếp nghèo với sự bóng bẩy vô tâm của Tân. *(Cấm lặp: Không đẩy giọng Huyền thành bi kịch gào khóc; mệt và cứng cỏi.)*
- **Âm thanh / nhịp cảnh:** Chổi tre bếp `SFX-79`, room tone ngày/đêm, còi tàu/ga 1930s `SFX-100`.

**`T242`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[tired, flat]` · ghi chú gốc: *Ba bốn tháng xó bếp*) -> `voice/locked-2026-12-27/NGUOI_DAN/T242_NGUOI_DAN_55662e08023d.wav`
```text
[flat] Ba bốn tháng sống dưới xó bếp. Huyền quen với những bữa cơm cùng người hầu. Quen với chiếc giường riêng.
```

**`T242.01`** (`NGƯỜI DẪN` · nghỉ 0,75 s · ghi chú gốc: *Ba bốn tháng xó bếp*) -> `voice/locked-2026-12-27/NGUOI_DAN/T242.01_NGUOI_DAN_92aa4d285f67.wav`
```text
Quen với ánh mắt lạnh nhạt. Có khi cô ngồi bên ngọn đèn dầu nhỏ. Chờ chồng đến bốn giờ đêm.
```

**`T242.02`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[flatly]` · ghi chú gốc: *Ba bốn tháng xó bếp*) -> `voice/locked-2026-12-27/NGUOI_DAN/T242.02_NGUOI_DAN_2a8ed187f6ca.wav`
```text
[flatly] Kim về, đập cửa thình thình. Uống chén nước cô rót. Rửa mặt vào chậu thau cô bưng.
```

**`T242.03`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[tired, flat]` · ghi chú gốc: *Ba bốn tháng xó bếp*) -> `voice/locked-2026-12-27/NGUOI_DAN/T242.03_NGUOI_DAN_804e0ceb36ee.wav`
```text
Vứt mũ áo xuống giường cho cô dọn. Rồi lên giường ngủ. Không một lời cảm ơn.
```

**`T242.04`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[low, steady]` · ghi chú gốc: *Ba bốn tháng xó bếp*) -> `voice/locked-2026-12-27/NGUOI_DAN/T242.04_NGUOI_DAN_21041519a2c7.wav`
```text
[steady] Không một lời sai bảo. Chính sách khinh bỉ bằng im lặng ấy tàn nhẫn bằng vạn sự chửi rủa. Có khi một câu mắng còn dễ chịu hơn sự im lặng kéo dài ngày này sang ngày khác.
```

**`T242.01`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[quietly, weary] → [flatly]` · ghi chú gốc: *Về thăm nhà*) -> `voice/locked-2026-12-27/NGUOI_DAN/T242.01_dup2_NGUOI_DAN_39e3f433c415.wav`
```text
[weary] Một hôm về thăm nhà, cả nhà lãnh đạm hẳn với Huyền. Thầy cô lườm một cái, xo vai thất vọng. [flatly] Mẹ cô cũng không thèm hỏi một lời.
```

**`T242.01.01`** (`NGƯỜI DẪN` · nghỉ 0,75 s · ghi chú gốc: *Về thăm nhà*) -> `voice/locked-2026-12-27/NGUOI_DAN/T242.01.01_NGUOI_DAN_a9ed58bbad7d.wav`
```text
Chị cô gọi xuống bếp, khẽ hỏi hai vợ chồng ăn ở ra sao. Huyền đáp bừa rằng mình chẳng hề làm gì cả. Nước mắt lập tức cải chính lời nói ấy.
```

**`T242.01.02`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[hollow]` · ghi chú gốc: *Về thăm nhà*) -> `voice/locked-2026-12-27/NGUOI_DAN/T242.01.02_NGUOI_DAN_10730d636a66.wav`
```text
Cô vội ra về như người đi trốn. Từ đấy… cô không bao giờ còn trông thấy mặt bố mẹ nữa.
```

**`T242.02`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[steady]` · ghi chú gốc: *Tìm Tân*) -> `voice/locked-2026-12-27/NGUOI_DAN/T242.02_dup2_NGUOI_DAN_4e2c08dc79f2.wav`
```text
[steady] Thế nhưng giữa những tháng ngày tủi nhục ấy. Có một điều Huyền vẫn chưa thể dứt bỏ. Đó là Tân.
```

**`T242.02.01`** (`NGƯỜI DẪN` · nghỉ 0,75 s · ghi chú gốc: *Tìm Tân*) -> `voice/locked-2026-12-27/NGUOI_DAN/T242.02.01_NGUOI_DAN_5367bc37780f.wav`
```text
Không hẳn vì cô còn yêu hắn như trước. Mà vì cô chưa chịu nổi ý nghĩ mình đã đánh đổi tất cả cho một người chẳng hề đoái hoài. Nếu Tân còn thương cô.
```

**`T242.02.02`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[quietly]` · ghi chú gốc: *Tìm Tân*) -> `voice/locked-2026-12-27/NGUOI_DAN/T242.02.02_NGUOI_DAN_2e4fb13f6005.wav`
```text
Nỗi nhục này ít ra còn có một lý do. Nếu hắn cũng bỏ cô… vậy những tháng ngày dưới xó bếp này là vì cái gì?
```

**`T242.02.03`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[thoughtful] → [low, steady]` · ghi chú gốc: *Tìm Tân*) -> `voice/locked-2026-12-27/NGUOI_DAN/T242.02.03_NGUOI_DAN_f5d63ab23147.wav`
```text
[thoughtful] Người ta khi mất hết thường bám vào hy vọng cuối cùng. [steady] Dù hy vọng ấy chính là thứ đã đẩy mình xuống vực.
```

**`T242.025`** (`NGƯỜI DẪN` · nghỉ 0,65 s · ghi chú gốc: *Một buổi chiều*) -> `voice/locked-2026-12-27/NGUOI_DAN/T242.025_NGUOI_DAN_69504b2df5b9.wav`
```text
Một buổi chiều, Huyền lẳng lặng tìm đến biệt thự Tân. Cô cần nghe chính miệng hắn nói. Hắn còn muốn ở bên cô hay không.
```

**`T242.03`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[quietly]` · ghi chú gốc: *Biệt thự Tân*) -> `voice/locked-2026-12-27/NGUOI_DAN/T242.03_dup2_NGUOI_DAN_5f8d95be75be.wav`
```text
Đứng trước biệt thự Tân, Huyền nghe tiếng đàn violon vọng ra. Cô khẽ đẩy cổng sắt. Bước qua sân cuội.
```

**`T242.03.01`** (`NGƯỜI DẪN` · nghỉ 0,65 s · ghi chú gốc: *Biệt thự Tân*) -> `voice/locked-2026-12-27/NGUOI_DAN/T242.03.01_NGUOI_DAN_ccadaa14caf3.wav`
```text
Rồi rón rén lên cầu thang gỗ lim. Dưới ánh đèn chùm, Tân đang tựa bên cột cẩm thạch, thong thả kéo đàn. Nghe tiếng động, hắn chỉ hơi quay đầu.
```

**`T242.03.02`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[quietly]` · ghi chú gốc: *Biệt thự Tân*) -> `voice/locked-2026-12-27/NGUOI_DAN/T242.03.02_NGUOI_DAN_f2560b0b86ad.wav`
```text
Rồi tiếp tục bản nhạc. Huyền đứng chờ. Mấy tháng qua, cuộc đời cô đã thay đổi đến mức chẳng còn nhận ra.
```

**`T242.03.03`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[flatly]` · ghi chú gốc: *Biệt thự Tân*) -> `voice/locked-2026-12-27/NGUOI_DAN/T242.03.03_NGUOI_DAN_27f7e751baaa.wav`
```text
[flatly] Vậy mà Tân vẫn ung dung như thể chưa từng có chuyện gì xảy ra. Kéo xong bản nhạc, hắn mới đến gần, hôn nhẹ lên má cô. Hóa ra… chuyện vỡ lở giữa Huyền và Kim.
```

**`T242.03.04`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[flatly]` · ghi chú gốc: *Biệt thự Tân*) -> `voice/locked-2026-12-27/NGUOI_DAN/T242.03.04_NGUOI_DAN_7ef3d13244b2.wav`
```text
[flatly] Tân vẫn chưa hề hay biết.
```

**`T242.04`** (`HUYỀN` · nghỉ 0,55 s · `[quietly, weary]` · ghi chú gốc: *Hỏi yêu*) -> `voice/locked-2026-12-27/HUYEN/T242.04_dup2_HUYEN_4a5de1caefcc.wav`
```text
[quietly, weary] Tân ơi, chúng mình yêu nhau thế này có ích gì không? Để làm gì nhỉ? Chúng ta có phương kế gì làm cho lòng yêu trường cửu được không?
```

**`T242.05`** (`TÂN` · nghỉ 0,65 s · `[smooth]` · ghi chú gốc: *Được ngày nào*) -> `voice/locked-2026-12-27/TAN/T242.05_TAN_a2ca6b0a4192.wav`
```text
[smooth] Yêu là để yêu. Được ngày nào hay ngày ấy. Lòng yêu không phải sự trường cửu, Thì ai làm thế nào cho nó trường cửu được.
```

**`T242.06`** (`HUYỀN` · nghỉ 0,55 s · `[guarded]` · ghi chú gốc: *Muốn mãi*) -> `voice/locked-2026-12-27/HUYEN/T242.06_HUYEN_d49265f59a59.wav`
```text
[guarded] Mình nghĩ thế, nhưng tôi nghĩ khác. Tôi muốn chúng ta phải được yêu nhau mãi mới được.
```

**`T242.07`** (`TÂN` · nghỉ 0,75 s · `[sarcastic]` · ghi chú gốc: *Thù ghét hôn sự*) -> `voice/locked-2026-12-27/TAN/T242.07_TAN_409cc7af7b33.wav`
```text
[sarcastic] Ồ, té ra em vẫn chưa hiểu anh… Em muốn ly dị chồng à? Để lấy Tân à?
```

**`T242.07.01`** (`TÂN` · nghỉ 0,75 s · `[icy]` · ghi chú gốc: *Thù ghét hôn sự*) -> `voice/locked-2026-12-27/TAN/T242.07.01_TAN_176e0762ad34.wav`
```text
[icy] Không đời nào. Anh thù ghét hôn sự. Nếu ta lấy nhau, ái tình sẽ tiêu diệt.
```

**`T242.07.02`** (`TÂN` · nghỉ 0,75 s · `[smooth] → [icy]` · ghi chú gốc: *Thù ghét hôn sự*) -> `voice/locked-2026-12-27/TAN/T242.07.02_TAN_ac760ceec376.wav`
```text
[smooth] Muốn lòng yêu trường cửu, chỉ cứ vụng trộm thế này thôi. [icy] Vì đâu Tân lại đi yêu một người đàn bà có chồng? Vì yêu như thế không lụy đến mình.
```

**`T242.07.03`** (`TÂN` · nghỉ 0,75 s · `[smooth]` · ghi chú gốc: *Thù ghét hôn sự*) -> `voice/locked-2026-12-27/TAN/T242.07.03_TAN_b40b51187f91.wav`
```text
[smooth] Người đàn bà trút cái cặn bã của ái tình vào đầu chồng. Dành riêng cho nhân tình những gì đáng gọi là tinh hoa.
```

**`T243`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[flatly] → [measured] → [icy]` · ghi chú gốc: *Văn minh là dã man*) -> `voice/locked-2026-12-27/NGUOI_DAN/T243_NGUOI_DAN_bc60d42183be.wav`
```text
[flatly] Huyền nghe mà lạnh người. Hóa ra điều cô tưởng là tình yêu có thể nương tựa. Với Tân lại là cuộc tình chỉ đẹp khi chẳng ai phải chịu trách nhiệm. [measured] Những lý lẽ ấy trước kia từng khiến cô say mê. Nhưng giờ đây, sau bao tháng ngày nhục nhã. Chúng chỉ khiến cô thêm bất bình. [icy] Một quan niệm như thế mà gọi là văn minh. Thì văn minh chẳng khác gì dã man.
```

**`T243.01`** (`HUYỀN` · nghỉ 0,55 s · `[cool, poised]` · ghi chú gốc: *Không yêu nữa*) -> `voice/locked-2026-12-27/HUYEN/T243.01_HUYEN_2006df9a7bc5.wav`
```text
[cool, poised] Nếu thế… thì tôi không thể yêu anh được nữa.
```

**`T243.02`** (`TÂN` · nghỉ 0,65 s · `[sarcastic] → [icy]` · ghi chú gốc: *Cổ hủ*) -> `voice/locked-2026-12-27/TAN/T243.02_TAN_02ac37f14f42.wav`
```text
[sarcastic] Đàn bà giống nhau như đúc. Trước anh tưởng Huyền cũng khá. Bây giờ mới rõ em cũng cổ hủ như bọn tam tòng tứ đức. [icy] Trước khi yêu tôi, cô rõ tôi là hạng người nào rồi. Cô tự do yêu tôi. Chứ không phải chuyện vật nài, quyến rũ, ép uổng gì cả.
```

**`T243.03`** (`HUYỀN` · nghỉ 0,65 s · `[quietly, weary] → [low, steady]` · ghi chú gốc: *Vỡ lở*) -> `voice/locked-2026-12-27/HUYEN/T243.03_HUYEN_72fd090eed81.wav`
```text
[quietly, weary] Nhưng ngộ việc này vỡ lở thì số phận em sẽ thế nào? [low, steady] Việc vỡ lở rồi, anh ạ. Em muốn anh cứu vớt em ra khỏi mọi hình phạt của chồng. Nhưng anh đã thế, thì em cũng đành từ đây.
```

**`T243.04`** (`TÂN` · nghỉ 0,65 s · `[disbelieving]` · ghi chú gốc: *Sao không chối*) -> `voice/locked-2026-12-27/TAN/T243.04_TAN_71452af524c8.wav`
```text
[disbelieving] Vỡ lở thế nào? Sao nó vẫn tiếp anh tử tế? Huyền ngu quá đi mất. Sao lại không chối cãi? Biết đâu nó chỉ ghen bóng ghen gió?
```

**`T243.05`** (`HUYỀN` · nghỉ 0,55 s · `[quietly, weary] → [icy]` · ghi chú gốc: *Biết rõ cả*) -> `voice/locked-2026-12-27/HUYEN/T243.05_HUYEN_702d7c0249a0.wav`
```text
[quietly, weary] Khốn nỗi, chồng em biết rõ cả rồi. Chối cãi gì nữa, Hay là tại anh có cô nhân tình nào nữa?
```

**`T243.06`** (`TÂN` · nghỉ 0,65 s · `[confident] → [smooth]` · ghi chú gốc: *Dăm bẩy cô*) -> `voice/locked-2026-12-27/TAN/T243.06_TAN_e1f1ebded221.wav`
```text
[confident] Lúc nào anh cũng có dăm bẩy cô nhân tình. Có lẽ ai rình mò em rồi thù em thật đấy. [smooth] Vì đối với em, anh yêu em nhất. Còn những ả khác chỉ là những thứ đồ chơi tạm bợ.
```

**`T244`** (`HUYỀN` · nghỉ 0,55 s · `[quietly, bitter]` · ghi chú gốc: *Đồ chơi*) -> `voice/locked-2026-12-27/HUYEN/T244_HUYEN_7886dfe1365e.wav`
```text
[quietly, bitter] Còn em… dễ em không là một thú đồ chơi?
```

**`T244.01`** (`TÂN` · nghỉ 0,75 s · `[smooth] → [dryly]` · ghi chú gốc: *Sắp sang Pháp*) -> `voice/locked-2026-12-27/TAN/T244.01_TAN_c7188dbfc335.wav`
```text
[smooth] Lòng yêu em của anh đặc biệt, khác hẳn. Không thể dùng lời mà tả được. [dryly] Vả lại anh có ở nhà lâu đâu. Độ một tháng nữa, anh xuống tàu đi Pháp rồi. Em cứ việc ở nhà thờ chồng. Nghĩ đến anh. Yêu anh trong tâm.
```

**`T244.02`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[quietly]` · ghi chú gốc: *Hai nhẫn*) -> `voice/locked-2026-12-27/NGUOI_DAN/T244.02_NGUOI_DAN_178239a574d6.wav`
```text
Tân thở dài, ôm đầu nghĩ ngợi… Hắn ngả mình trên ghế. Im lặng đến gần nửa giờ.
```

**`T244.02.01`** (`NGƯỜI DẪN` · nghỉ 0,75 s · ghi chú gốc: *Hai nhẫn*) -> `voice/locked-2026-12-27/NGUOI_DAN/T244.02.01_NGUOI_DAN_7d7c9871a084.wav`
```text
Rồi như vừa nghĩ ra một phương kế. Hắn đứng dậy, mở tủ bạc. Lấy ra một chiếc nhẫn kim cương cùng hai tờ giấy nhận thực mua hàng.
```

**`T244.02.02`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[conversational]` · ghi chú gốc: *Hai nhẫn*) -> `voice/locked-2026-12-27/NGUOI_DAN/T244.02.02_NGUOI_DAN_614e17fbcff6.wav`
```text
Giấy nhận thực, nói theo thời nay, là giấy chứng nhận món hàng thật. Kèm hóa đơn để sau này bán lại không bị ép giá. Chưa hết, hắn còn tháo chiếc nhẫn kim cương đang đeo ở ngón út.
```

**`T244.02.03`** (`NGƯỜI DẪN` · nghỉ 0,75 s · ghi chú gốc: *Hai nhẫn*) -> `voice/locked-2026-12-27/NGUOI_DAN/T244.02.03_NGUOI_DAN_89f07101d9e4.wav`
```text
Hai chiếc nhẫn sáng lấp lánh trong lòng bàn tay. Tân cầm tay Huyền, dịu giọng nói.
```

**`T244.03`** (`TÂN` · nghỉ 0,75 s · `[smooth] → [warmly]` · ghi chú gốc: *Phòng thân*) -> `voice/locked-2026-12-27/TAN/T244.03_TAN_431c213f1eea.wav`
```text
[smooth] Đây là phương kế cuối cùng. Em cầm lấy hai nhẫn này mà phòng thân. Nếu bị ly dị, hoặc vẫn ở với nó, hoặc về ở với bố mẹ, hoặc lấy người khác, hoặc tìm sinh kế độc lập. Hai nhẫn này cũng hữu ích cả. [warmly] Anh chỉ yêu cầu một điều. Hình ảnh của anh mãi mãi tồn tại trong tâm hồn em.
```

**`T245`** (`NGƯỜI DẪN` · nghỉ 0,75 s · ghi chú gốc: *Như gái giang hồ*) -> `voice/locked-2026-12-27/NGUOI_DAN/T245_NGUOI_DAN_9114e124d579.wav`
```text
Hai nhẫn kim cương nằm trong lòng bàn tay Huyền. Chúng có thể giúp cô sống qua những ngày khốn khó. Nhưng cô không đến đây để xin tiền.
```

**`T245.01`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[quietly]` · ghi chú gốc: *Như gái giang hồ*) -> `voice/locked-2026-12-27/NGUOI_DAN/T245.01_NGUOI_DAN_1dfa5cb74a86.wav`
```text
Cô đến vì tưởng mình vẫn còn một người yêu. Và giờ đây, người ấy lại muốn dùng hai chiếc nhẫn để khép lại tất cả. Cử chỉ ấy khiến cô ngượng cả mặt.
```

**`T245.02`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[icy]` · ghi chú gốc: *Như gái giang hồ*) -> `voice/locked-2026-12-27/NGUOI_DAN/T245.02_NGUOI_DAN_6f66aee362ff.wav`
```text
[smooth] Tân coi cô như gái giang hồ. Tờ giấy bạc của khách làng chơi đưa cho gái mãi dâm. Hay hai nhẫn kim cương để vào tay cô.
```

**`T245.03`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[flatly]` · ghi chú gốc: *Như gái giang hồ*) -> `voice/locked-2026-12-27/NGUOI_DAN/T245.03_NGUOI_DAN_6b3cfbaa54c0.wav`
```text
[flatly] Giá trị khác nhau… ý nghĩa chỉ là một.
```

**`T245.01`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[steady] → [measured] → [cool, poised]` · ghi chú gốc: *Ném nhẫn*) -> `voice/locked-2026-12-27/NGUOI_DAN/T245.01_dup2_NGUOI_DAN_9ac84fae02fb.wav`
```text
[steady] Huyền đứng phắt dậy. Cô xé nát hai tờ giấy nhận thực, ném về phía Tân. Rồi ném trả cả hai chiếc nhẫn kim cương. [measured] Tân gọi với theo hai ba lần. Nhưng Huyền không quay lại. Cô đã đánh mất quá nhiều vì người đàn ông ấy. [cool, poised] Và lần này, cô không muốn đánh mất thêm lòng tự trọng của mình. Từ hôm ấy, Huyền không bao giờ gặp mặt Tân nữa.
```

**`T246`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[dryly]` · ghi chú gốc: *Tờ báo Sài Gòn*) -> `voice/locked-2026-12-27/NGUOI_DAN/T246_NGUOI_DAN_8cefdf2645b4.wav`
```text
[dryly] Tân sắp sang Pháp. Hắn đã nói thế. Huyền cũng tưởng thế.
```

**`T246.01`** (`NGƯỜI DẪN` · nghỉ 0,75 s · ghi chú gốc: *Tờ báo Sài Gòn*) -> `voice/locked-2026-12-27/NGUOI_DAN/T246.01_NGUOI_DAN_c4312510ae20.wav`
```text
Nào ngờ, ít lâu sau, trên một tờ nhật trình. Cô lại thấy cái mặt người tình cũ. Không phải ở bến tàu.
```

**`T246.02`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[wryly]` · ghi chú gốc: *Tờ báo Sài Gòn*) -> `voice/locked-2026-12-27/NGUOI_DAN/T246.02_NGUOI_DAN_f5018e9772f1.wav`
```text
[wryly] Cũng chẳng phải nơi đất khách quê người. Mà ở một cuộc thi sắc đẹp tận Sài Gòn. Giữa hàng ghế đầu, lẫn với ban giám khảo.
```

**`T246.03`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[sarcastic] → [dryly]` · ghi chú gốc: *Tờ báo Sài Gòn*) -> `voice/locked-2026-12-27/NGUOI_DAN/T246.03_NGUOI_DAN_f20ee9893a3e.wav`
```text
[sarcastic] Tân ngồi đó, đường hoàng, lịch thiệp. Trước mặt hắn là những người đẹp đang khoe sắc. [dryly] Hay thật.
```

**`T246.04`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[sarcastic] → [dryly]` · ghi chú gốc: *Tờ báo Sài Gòn*) -> `voice/locked-2026-12-27/NGUOI_DAN/T246.04_NGUOI_DAN_2a2b8ff295d2.wav`
```text
[sarcastic] Người đàn ông từng giảng giải rằng hôn nhân sẽ giết chết ái tình. Từng khuyên Huyền cứ ở nhà thờ chồng. [dryly] Còn mình thì ung dung đi thưởng thức sắc đẹp thiên hạ.
```

**`T246.05`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[wryly]` · ghi chú gốc: *Tờ báo Sài Gòn*) -> `voice/locked-2026-12-27/NGUOI_DAN/T246.05_NGUOI_DAN_9a9ee6780ee0.wav`
```text
[wryly] Hóa ra ái tình của Tân không chết. Nó chỉ đổi chỗ mà thôi. Huyền nhìn tấm ảnh.
```

**`T246.06`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[quietly, bitter]` · ghi chú gốc: *Tờ báo Sài Gòn*) -> `voice/locked-2026-12-27/NGUOI_DAN/T246.06_NGUOI_DAN_d2654a715c55.wav`
```text
[bitter] Càng nhìn càng thấy cay đắng. Rồi cô xé nát tờ báo. Nhưng điều khiến cô tức giận nhất.
```

**`T246.07`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[low, steady]` · ghi chú gốc: *Tờ báo Sài Gòn*) -> `voice/locked-2026-12-27/NGUOI_DAN/T246.07_NGUOI_DAN_1082ef402a28.wav`
```text
[steady] Có lẽ không phải vì Tân đang ngồi giữa những người đẹp. Mà vì sau tất cả những gì đã xảy ra… hắn vẫn có thể sống vui vẻ như chưa từng làm tổn thương ai.
```

**`T247`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[brisk]` · ghi chú gốc: *Hỏi tin*) -> `voice/locked-2026-12-27/NGUOI_DAN/T247_NGUOI_DAN_90a778834cd2.wav`
```text
Xé báo thì xé. Nhưng chuyện đâu đã xong. Hôm sau, Huyền lấy danh nghĩa chồng đi dò hỏi tin tức Tân.
```

**`T247.01`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[flatly]` · ghi chú gốc: *Hỏi tin*) -> `voice/locked-2026-12-27/NGUOI_DAN/T247.01_NGUOI_DAN_165164f7ad3b.wav`
```text
[flatly] Và cô biết được một điều. Hắn chưa đi Pháp. Không những chưa đi.
```

**`T247.02`** (`NGƯỜI DẪN` · nghỉ 0,65 s · ghi chú gốc: *Hỏi tin*) -> `voice/locked-2026-12-27/NGUOI_DAN/T247.02_NGUOI_DAN_ad4d67c332a5.wav`
```text
Mà còn ở Sài Gòn ít nhất ba tháng nữa. Chờ một người bạn thu xếp công việc để cùng lên đường. Huyền hỏi kỹ địa chỉ.
```

**`T247.03`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[steady]` · ghi chú gốc: *Hỏi tin*) -> `voice/locked-2026-12-27/NGUOI_DAN/T247.03_NGUOI_DAN_a0dc59e2ee2e.wav`
```text
[steady] Người ta nói đến đâu, cô nhớ đến đấy. Rồi cô cáo lui. Không khóc.
```

**`T247.04`** (`NGƯỜI DẪN` · nghỉ 0,65 s · ghi chú gốc: *Hỏi tin*) -> `voice/locked-2026-12-27/NGUOI_DAN/T247.04_NGUOI_DAN_ea5c6caf9669.wav`
```text
Không than. Cũng chẳng nói thêm lời nào. Nhưng từ lúc bước ra khỏi cửa.
```

**`T247.05`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[low, steady]` · ghi chú gốc: *Hỏi tin*) -> `voice/locked-2026-12-27/NGUOI_DAN/T247.05_NGUOI_DAN_a57891bad718.wav`
```text
[steady] Trong đầu cô đã có một quyết định.
```

**`T247.01`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[steady]` · ghi chú gốc: *Thư để lại*) -> `voice/locked-2026-12-27/NGUOI_DAN/T247.01_dup2_NGUOI_DAN_214d754f0318.wav`
```text
[steady] Đi Sài Gòn. Phải… Huyền quyết định đi tìm Tân.
```

**`T247.01.01`** (`NGƯỜI DẪN` · nghỉ 0,75 s · ghi chú gốc: *Thư để lại*) -> `voice/locked-2026-12-27/NGUOI_DAN/T247.01.01_NGUOI_DAN_a603201deed4.wav`
```text
Người đàn ông ấy từng bảo cô cứ ở nhà mà nhớ hắn. Yêu hắn trong tâm tưởng. Nhưng Huyền không chịu ngồi yên nữa.
```

**`T247.01.02`** (`NGƯỜI DẪN` · nghỉ 0,75 s · ghi chú gốc: *Thư để lại*) -> `voice/locked-2026-12-27/NGUOI_DAN/T247.01.02_NGUOI_DAN_90707d09c75b.wav`
```text
Cô để lại cho Kim một lá thư. Không kể lể dài dòng. Chỉ xin vắng nhà ít lâu.
```

**`T247.01.03`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[flatly]` · ghi chú gốc: *Thư để lại*) -> `voice/locked-2026-12-27/NGUOI_DAN/T247.01.03_NGUOI_DAN_745c346430d8.wav`
```text
[flatly] Đi đâu, làm gì, sớm muộn rồi ông cũng biết. Và nếu cô không trở về… thì cứ coi như cô đã chết.
```

**`T247.01.04`** (`NGƯỜI DẪN` · nghỉ 0,75 s · ghi chú gốc: *Thư để lại*) -> `voice/locked-2026-12-27/NGUOI_DAN/T247.01.04_NGUOI_DAN_52cc90e3c37e.wav`
```text
Một câu viết ra nhẹ tênh. Nhưng đủ để hiểu Huyền đã chẳng còn thiết giữ lấy cuộc sống cũ. Lần này, cô không xin Tân đưa đi.
```

**`T247.01.05`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[low, steady]` · ghi chú gốc: *Thư để lại*) -> `voice/locked-2026-12-27/NGUOI_DAN/T247.01.05_NGUOI_DAN_ce5c36ff6cc3.wav`
```text
[steady] Cô tự đi tìm hắn.
```

**`T247.02`** (`NGƯỜI DẪN` · nghỉ 1,40 s · `[brisk]` · ghi chú gốc: *Tàu vào Nam*) -> `voice/locked-2026-12-27/NGUOI_DAN/T247.02_dup2_NGUOI_DAN_29f73170ad18.wav`
```text
Nói đi là đi. Huyền đem bán đồ nữ trang, đổi lấy tiền lộ phí. Buổi trưa hôm sau, cô đã có mặt trên chuyến xe lửa tốc hành vào Nam Kỳ.
```

**`T247.02.01`** (`NGƯỜI DẪN` · nghỉ 1,40 s · ghi chú gốc: *Tàu vào Nam*) -> `voice/locked-2026-12-27/NGUOI_DAN/T247.02.01_NGUOI_DAN_6b524ae8ed9b.wav`
```text
Không còn áo gấm lộng lẫy. Không còn những cuộc vui sang trọng. Cũng chẳng còn chiếc ô tô của Tân đợi sẵn ở đầu phố.
```

**`T247.02.02`** (`NGƯỜI DẪN` · nghỉ 1,40 s · `[tired, flat]` · ghi chú gốc: *Tàu vào Nam*) -> `voice/locked-2026-12-27/NGUOI_DAN/T247.02.02_NGUOI_DAN_f24c6ce026df.wav`
```text
[flat] Chỉ có một người đàn bà co ro trong chiếc áo măng tô. Ngồi nép ở góc tối toa tàu hạng tư. Bên cạnh là chiếc va ly nhỏ.
```

**`T247.02.03`** (`NGƯỜI DẪN` · nghỉ 1,40 s · ghi chú gốc: *Tàu vào Nam*) -> `voice/locked-2026-12-27/NGUOI_DAN/T247.02.03_NGUOI_DAN_ee704f5546ef.wav`
```text
Trong va ly là áo trắng, giày cao gót đầu tiên mòn gót, khăn tay rỗng và cuốn nhật ký. Sân ga đông nghịt người. Kẻ ôm vai, người bịn rịn.
```

**`T247.02.04`** (`NGƯỜI DẪN` · nghỉ 1,40 s · `[measured] → [flatly]` · ghi chú gốc: *Tàu vào Nam*) -> `voice/locked-2026-12-27/NGUOI_DAN/T247.02.04_NGUOI_DAN_c6226639f0c7.wav`
```text
[measured] Tiếng gọi nhau, tiếng dặn dò, tiếng cười nói chen lẫn tiếng còi tàu. [flatly] Còn Huyền? Không ai tiễn.
```

**`T247.02.05`** (`NGƯỜI DẪN` · nghỉ 1,40 s · ghi chú gốc: *Tàu vào Nam*) -> `voice/locked-2026-12-27/NGUOI_DAN/T247.02.05_NGUOI_DAN_f5436ef909aa.wav`
```text
Mà cô cũng chẳng muốn ai trông thấy mình. Cô chỉ mong đoàn tàu mau chuyển bánh. Bởi Hà Nội lúc này chẳng còn gì khiến cô muốn ngoảnh đầu nhìn lại.
```

**`T247.02.06`** (`NGƯỜI DẪN` · nghỉ 1,40 s · `[measured]` · ghi chú gốc: *Tàu vào Nam*) -> `voice/locked-2026-12-27/NGUOI_DAN/T247.02.06_NGUOI_DAN_c01e43e0e4df.wav`
```text
[measured] Tiếng còi vang lên. Bánh sắt bắt đầu lăn. Và giữa những hành khách đang vẫy tay chào người thân.
```

**`T247.02.07`** (`NGƯỜI DẪN` · nghỉ 1,40 s · `[wryly]` · ghi chú gốc: *Tàu vào Nam*) -> `voice/locked-2026-12-27/NGUOI_DAN/T247.02.07_NGUOI_DAN_9b177b6645de.wav`
```text
[wryly] Huyền vẫn ngồi im, giấu mặt trong cổ áo. Tân từng bảo cô cứ yêu hắn trong tâm tưởng… Nhưng người đàn bà ấy đã mua vé tàu thật.
```

**`T247.02.08`** (`NGƯỜI DẪN` · nghỉ 1,40 s · `[flatly]` · ghi chú gốc: *Tàu vào Nam*) -> `voice/locked-2026-12-27/NGUOI_DAN/T247.02.08_NGUOI_DAN_d69dec434bdd.wav`
```text
[flatly] Đi một quãng đường thật. Để tìm đến một người đàn ông chỉ muốn giữ tình yêu trong lời nói.
```

**`T247.03`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[steady]` · ghi chú gốc: *Con tàu rời Hà Nội*) -> `voice/locked-2026-12-27/NGUOI_DAN/T247.03_dup2_NGUOI_DAN_f17d0c452dec.wav`
```text
[steady] Con tàu rời Hà Nội. Những mái nhà quen thuộc lùi dần. Rồi phố xá cũng khuất hẳn sau những cánh đồng.
```

**`T247.03.01`** (`NGƯỜI DẪN` · nghỉ 0,85 s · ghi chú gốc: *Con tàu rời Hà Nội*) -> `voice/locked-2026-12-27/NGUOI_DAN/T247.03.01_NGUOI_DAN_1f3810c56c30.wav`
```text
Huyền ngồi nép bên cửa sổ toa hạng tư. Chiếc va ly nhỏ đặt dưới chân. Mới ít lâu trước, cô còn là bà tham tá Kim.
```

**`T247.03.02`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[quietly]` · ghi chú gốc: *Con tàu rời Hà Nội*) -> `voice/locked-2026-12-27/NGUOI_DAN/T247.03.02_NGUOI_DAN_dee0e2186310.wav`
```text
Được chồng đưa đi dự tiệc. Có ô tô sang trọng đón đưa. Giờ đây, chẳng ai biết người đàn bà ngồi lặng lẽ trong góc toa kia là ai.
```

**`T247.03.03`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[measured]` · ghi chú gốc: *Con tàu rời Hà Nội*) -> `voice/locked-2026-12-27/NGUOI_DAN/T247.03.03_NGUOI_DAN_c0c7040375d4.wav`
```text
[measured] Mà có lẽ, Huyền cũng chẳng muốn ai nhận ra mình.
```

**`T247.04`** (`NGƯỜI DẪN` · nghỉ 0,85 s · ghi chú gốc: *Qua những miền đất lạ*) -> `voice/locked-2026-12-27/NGUOI_DAN/T247.04_dup2_NGUOI_DAN_3eb83218c887.wav`
```text
Con tàu cứ thế đi về phương Nam. Qua những cánh đồng trải dài. Những dãy núi xanh mờ.
```

**`T247.04.01`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[quietly]` · ghi chú gốc: *Qua những miền đất lạ*) -> `voice/locked-2026-12-27/NGUOI_DAN/T247.04.01_NGUOI_DAN_c3bb9c40c8aa.wav`
```text
Những nhà ga xa lạ mà Huyền chưa từng đặt chân đến. Ban ngày, nắng hắt qua cửa sổ. Đêm xuống, bóng tối phủ kín những miền đất lạ.
```

**`T247.04.02`** (`NGƯỜI DẪN` · nghỉ 0,85 s · ghi chú gốc: *Qua những miền đất lạ*) -> `voice/locked-2026-12-27/NGUOI_DAN/T247.04.02_NGUOI_DAN_b592fca3c088.wav`
```text
Người trên tàu có kẻ đi làm ăn. Người về thăm nhà. Người tìm một cuộc sống mới.
```

**`T247.04.03`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[thoughtful]` · ghi chú gốc: *Qua những miền đất lạ*) -> `voice/locked-2026-12-27/NGUOI_DAN/T247.04.03_NGUOI_DAN_f8d7c6111d80.wav`
```text
[thoughtful] Còn Huyền, cô đi tìm một người đàn ông. Một người từng nói yêu cô hơn tất cả. Nhưng cũng chính người ấy đã khiến cô hiểu rằng tình yêu đôi khi chẳng đi cùng trách nhiệm.
```

**`T247.04.04`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[low, steady]` · ghi chú gốc: *Qua những miền đất lạ*) -> `voice/locked-2026-12-27/NGUOI_DAN/T247.04.04_NGUOI_DAN_008a93c2d991.wav`
```text
[steady] Biết thế, cô vẫn đi. Bởi có những chuyện, dù đã nghe câu trả lời… người ta vẫn muốn tận mắt nhìn thấy sự thật.
```

**`T247.05`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[tired, flat]` · ghi chú gốc: *Sài Gòn trước mắt*) -> `voice/locked-2026-12-27/NGUOI_DAN/T247.05_dup2_NGUOI_DAN_faf8310e418e.wav`
```text
[tired, flat] Rồi Sài Gòn hiện ra. Một thành phố xa lạ, đông đúc và náo nhiệt. Người xe qua lại, cửa hiệu san sát.
```

**`T247.05.01`** (`NGƯỜI DẪN` · nghỉ 0,85 s · ghi chú gốc: *Sài Gòn trước mắt*) -> `voice/locked-2026-12-27/NGUOI_DAN/T247.05.01_NGUOI_DAN_4c6d9f4544e7.wav`
```text
Tiếng rao hàng chen lẫn những âm thanh mà Huyền chưa quen. Giữa dòng người ấy, cô đứng với chiếc va ly nhỏ trong tay. Ở Hà Nội, ít ra Huyền còn biết mình phải tìm ai, hỏi ai.
```

**`T247.05.02`** (`NGƯỜI DẪN` · nghỉ 0,85 s · ghi chú gốc: *Sài Gòn trước mắt*) -> `voice/locked-2026-12-27/NGUOI_DAN/T247.05.02_NGUOI_DAN_4ebea5006bda.wav`
```text
Còn tại Sài Gòn, cô chỉ có những tin tức đã dò hỏi được về Tân. Thành phố rộng lớn trước mặt. Nhưng tìm được một người trong thành phố ấy.
```

**`T247.05.03`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[flatly]` · ghi chú gốc: *Sài Gòn trước mắt*) -> `voice/locked-2026-12-27/NGUOI_DAN/T247.05.03_NGUOI_DAN_2a43555edd41.wav`
```text
[flatly] Hóa ra không đơn giản như mua một tấm vé tàu.
```

### `SC-14` — Đáy bể mò kim · `T248–T252.09` [NO-HUMOR ZONE]
**Cổng ngữ cảnh 5 lớp (`voice-director`):**
- *1. Không gian & mic:* Phố Sài Gòn mưa, Angkor/Nam Vang xa lạ → phòng khách sạn rẻ quạt trần quay đều (`T248.02d–T252.09`, kín và ngột ngạt).
- *2. Thể loại / Safe zone:* **`[NO-HUMOR ZONE]` TOÀN CẢNH** (0 hài/cười/mỉa, 0 `[sad]` bề mặt!). Kín đáo tuyệt đối đêm tiếp khách Bạc Liêu (`T250.01`).
- *3. Tâm lý, muốn/giấu & arc:* Huyền cạn dần từ sốt ruột (`T248`) → xấu hổ vỡ vụn (`T250.03`) → chai sạn mất cả thói quen hứa *lần cuối* (`T252.06–T252.09`). Ông chủ KS ngọt tính toán.
- *4. POV / trích lời trực tiếp:* Người kể giữ nhịp đều lạnh như nhật ký đếm từng bữa cơm và từng đêm trượt dài.
- *5. Bàn giao `06`/`06b` & `stability`:* Mưa `SFX-88`/`SFX-86`, quạt trần `SFX-121`, đếm xu `SFX-107`; **0 score** toàn cảnh; target `stability=0.48` (`T249–T249.01=0.56`, `T250.03=0.38`, `T252.06=0.44`).
- **Diễn xuất:** Người dẫn điềm tĩnh, hơi nặng nhịp khi lặp từng chặng chờ đợi vô vọng (`T248.01a..02f`). *(Cấm lặp: CẤM tag cười/mỉa; không biến chuyến đi thành du lịch hào hứng.)*
- **Âm thanh / nhịp cảnh:** Phố Sài Gòn/ga/khách sạn xa lạ, tiếng quạt/mưa, room tone phòng trọ trống.

**`T248`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[measured] → [tired, flat]` · ghi chú gốc: *Đáy bể mò kim*) -> `voice/locked-2026-12-27/NGUOI_DAN/T248_NGUOI_DAN_dcb9e817a689.wav`
```text
[measured] Đến Sài Gòn, Huyền tìm ngay địa chỉ của Tân. Cứ tưởng phen này sẽ gặp được người tình. Ai dè, hắn đã đi Đế Thiên Đế Thích du ngoạn, mấy tuần nữa mới về.
```

**`T248.001`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[flatly]` · ghi chú gốc: *Đáy bể mò kim*) -> `voice/locked-2026-12-27/NGUOI_DAN/T248.001_NGUOI_DAN_67fe11085588.wav`
```text
[flatly] Người có tiền thì đi chơi. Người hết tiền lại phải chạy theo người đi chơi. Đời đôi khi trớ trêu đến thế.
```

**`T248.002`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[steady]` · ghi chú gốc: *Đáy bể mò kim*) -> `voice/locked-2026-12-27/NGUOI_DAN/T248.002_NGUOI_DAN_3f96898d55b7.wav`
```text
[steady] Đáng lẽ Huyền cứ ở Sài Gòn mà đợi. Nhưng lòng đang nóng như lửa đốt, bảo ngồi yên sao được. Thế là cô đi Ăng-co.
```

**`T248.003`** (`NGƯỜI DẪN` · nghỉ 0,85 s · ghi chú gốc: *Đáy bể mò kim*) -> `voice/locked-2026-12-27/NGUOI_DAN/T248.003_NGUOI_DAN_0b005446c253.wav`
```text
Đến nơi, người ta bảo Tân vừa về Nam Vang. Cô lại đi Nam Vang. Đến khách sạn, người ta bảo hắn đã quay về Sài Gòn.
```

**`T248.004`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[tired, flat]` · ghi chú gốc: *Đáy bể mò kim*) -> `voice/locked-2026-12-27/NGUOI_DAN/T248.004_NGUOI_DAN_520ebe2f423f.wav`
```text
[flat] Huyền lại tất tả trở về. Tân đi du lịch một vòng cho vui. Huyền chạy theo một vòng, gần sạch túi.
```

**`T248.005`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[hollow]` · ghi chú gốc: *Đáy bể mò kim*) -> `voice/locked-2026-12-27/NGUOI_DAN/T248.005_NGUOI_DAN_bb68dce65aa5.wav`
```text
Đếm đi đếm lại, tiền còn đủ đúng hai bữa ăn…
```

**`T248.01`** (`NGƯỜI DẪN` · nghỉ 0,85 s · ghi chú gốc: *Vọng Các*) -> `voice/locked-2026-12-27/NGUOI_DAN/T248.01_NGUOI_DAN_0b092fa8179a.wav`
```text
Về tới Sài Gòn, Huyền lại dò được chỗ trọ của Tân. Tưởng trời thương, phen này cho gặp. Nhưng không.
```

**`T248.01a`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[tired, flat]` · ghi chú gốc: *Vọng Các*) -> `voice/locked-2026-12-27/NGUOI_DAN/T248.01a_NGUOI_DAN_520cdc1a0c25.wav`
```text
[flat] Hắn đã cùng bạn sang Vọng Các du sơn ngoạn thủy… Đến đây thì Huyền bắt đầu nghĩ quẩn. Hay Tân biết mình đang tìm, nên cố tình tránh mặt?
```

**`T248.01b`** (`NGƯỜI DẪN` · nghỉ 0,85 s · ghi chú gốc: *Vọng Các*) -> `voice/locked-2026-12-27/NGUOI_DAN/T248.01b_NGUOI_DAN_94eb46da7b95.wav`
```text
Nghĩ thế thì đau. Mà không nghĩ thế, cũng chẳng biết giải thích ra sao. Cô muốn đuổi theo đến tận Vọng Các.
```

**`T248.01c`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[measured] → [flatly]` · ghi chú gốc: *Vọng Các*) -> `voice/locked-2026-12-27/NGUOI_DAN/T248.01c_NGUOI_DAN_d08d08ba9122.wav`
```text
[measured] Nhưng hỏi ra mới biết, muốn sang kinh đô nước Xiêm phải ký quỹ hai trăm bạc. [flatly] Hai trăm bạc. Trong túi Huyền, tiền ăn hai bữa còn phải tính.
```

**`T248.01d`** (`NGƯỜI DẪN` · nghỉ 0,85 s · ghi chú gốc: *Vọng Các*) -> `voice/locked-2026-12-27/NGUOI_DAN/T248.01d_NGUOI_DAN_87946219f09f.wav`
```text
Người ta có thể yêu nhau không cần tính toán. Nhưng muốn đi tìm người yêu, vé tàu xe và tiền ký quỹ thì chẳng ai cho chịu. Đến đây, Huyền mới chịu dừng chân.
```

**`T248.01e`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[flatly]` · ghi chú gốc: *Vọng Các*) -> `voice/locked-2026-12-27/NGUOI_DAN/T248.01e_NGUOI_DAN_87bd486e87c0.wav`
```text
[flatly] Không phải vì hết yêu. Cũng chưa chắc vì hết giận… mà vì hết tiền.
```

**`T248.02`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[hollow]` · ghi chú gốc: *Hai bữa nữa*) -> `voice/locked-2026-12-27/NGUOI_DAN/T248.02_NGUOI_DAN_4d3d7afdddb2.wav`
```text
[hollow] Hai bữa ăn. Nghe thì còn được hai bữa. Nhưng ăn hết rồi sao?
```

**`T248.02a`** (`NGƯỜI DẪN` · nghỉ 0,85 s · ghi chú gốc: *Hai bữa nữa*) -> `voice/locked-2026-12-27/NGUOI_DAN/T248.02a_NGUOI_DAN_5199d2262d0e.wav`
```text
Trước kia, Huyền có thể ngồi hàng giờ nghĩ xem Tân yêu mình thật hay giả. Kim có đáng trách hay không. Văn minh rốt cuộc là cái gì.
```

**`T248.02b`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[tired, flat]` · ghi chú gốc: *Hai bữa nữa*) -> `voice/locked-2026-12-27/NGUOI_DAN/T248.02b_NGUOI_DAN_98c96ec32164.wav`
```text
[tired, flat] Giờ thì khỏi cần bàn chuyện cao xa. Trưa nay ăn gì? Tối nay ngủ đâu?
```

**`T248.02c`** (`NGƯỜI DẪN` · nghỉ 0,85 s · ghi chú gốc: *Hai bữa nữa*) -> `voice/locked-2026-12-27/NGUOI_DAN/T248.02c_NGUOI_DAN_535d18b572f3.wav`
```text
Mai lấy tiền nào trả khách sạn? Bụng đói có cái tài rất lạ. Nó khiến những chuyện từng tưởng lớn bằng trời bỗng bé lại.
```

**`T248.02d`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[low tone]` · ghi chú gốc: *Hai bữa nữa*) -> `voice/locked-2026-12-27/NGUOI_DAN/T248.02d_NGUOI_DAN_1a1675b82ca2.wav`
```text
[low tone] Ông chủ khách sạn bắt đầu nhìn cô khác trước. Bọn bồi cũng xì xào. Một người đàn bà trẻ, ở trọ một mình, ngày ngày đi tìm đàn ông, lại sắp hết tiền.
```

**`T248.02e`** (`NGƯỜI DẪN` · nghỉ 0,85 s · ghi chú gốc: *Hai bữa nữa*) -> `voice/locked-2026-12-27/NGUOI_DAN/T248.02e_NGUOI_DAN_65a7b3e0e956.wav`
```text
Thiên hạ chỉ cần chừng ấy là đủ dựng nên cả một câu chuyện. Huyền nghe, nhưng biết cãi vào đâu? Cô đã đi hàng nghìn cây số để tìm một người đàn ông.
```

**`T248.02f`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[hollow]` · ghi chú gốc: *Hai bữa nữa*) -> `voice/locked-2026-12-27/NGUOI_DAN/T248.02f_NGUOI_DAN_9e19e6bb3a95.wav`
```text
[hollow] Giờ đến một chỗ ngủ qua đêm… cô cũng không biết giữ bằng cách nào.
```

**`T249`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[smooth]` · ghi chú gốc: *Chủ khách sạn*) -> `voice/locked-2026-12-27/NGUOI_DAN/T249_NGUOI_DAN_d6a7beb4d280.wav`
```text
[smooth] Và đúng lúc ấy, ông chủ khách sạn bỗng trở nên tử tế lạ thường. Lão nói giọng Nam Bộ ngọt như mía lùi. Hết tiền thì có sao.
```

**`T249.01`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[measured]` · ghi chú gốc: *Chủ khách sạn* · trích lời gián tiếp chủ khách sạn) -> `voice/locked-2026-12-27/NGUOI_DAN/T249.01_NGUOI_DAN_82a6afd866c7.wav`
```text
[measured] Đàn bà trẻ đẹp như cô, lo gì chuyện cơm áo. Chỉ cần chịu khó trò chuyện riêng một đêm với một vị khách quý trong khách sạn. Mọi chuyện sẽ được thu xếp.
```

**`T249.02`** (`NGƯỜI DẪN` · nghỉ 0,75 s · ghi chú gốc: *Chủ khách sạn*) -> `voice/locked-2026-12-27/NGUOI_DAN/T249.02_NGUOI_DAN_e80f938ec4f6.wav`
```text
Nghe lão nói, cứ tưởng việc nhẹ nhàng lắm. Nhưng Huyền đâu phải không hiểu. Cái lão gọi là trò chuyện.
```

**`T249.03`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[flatly]` · ghi chú gốc: *Chủ khách sạn*) -> `voice/locked-2026-12-27/NGUOI_DAN/T249.03_NGUOI_DAN_70dac0aa92e7.wav`
```text
[flatly] Chẳng phải thứ chuyện người ta ngồi uống trà rồi ai về phòng nấy. Huyền từng được Tân tặng hai chiếc nhẫn kim cương. Cô còn đủ tự ái để ném trả.
```

**`T249.04`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[hollow]` · ghi chú gốc: *Chủ khách sạn*) -> `voice/locked-2026-12-27/NGUOI_DAN/T249.04_NGUOI_DAN_00dc33fe0284.wav`
```text
[hollow] Giờ một lão chủ khách sạn chỉ cần nhắc đến tiền ăn, tiền phòng… đã khiến cô không biết phải trả lời thế nào. Lão chẳng cần giỏi thuyết phục.
```

**`T249.05`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[flatly]` · ghi chú gốc: *Chủ khách sạn*) -> `voice/locked-2026-12-27/NGUOI_DAN/T249.05_NGUOI_DAN_ac8f95c85e77.wav`
```text
[flatly] Cái túi rỗng của Huyền đã nói hộ lão quá nhiều rồi.
```

**`T250`** (`NGƯỜI DẪN` · nghỉ 0,85 s · ghi chú gốc: *Đêm đầu tiên*) -> `voice/locked-2026-12-27/NGUOI_DAN/T250_NGUOI_DAN_30781d916a5e.wav`
```text
Huyền có muốn không? Nếu muốn, cô đã chẳng phải ngồi nghĩ ngợi đến thế. Nhưng không muốn… thì lấy gì mà sống?
```

**`T250.01`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[low, steady]` · ghi chú gốc: *Đêm đầu tiên*) -> `voice/locked-2026-12-27/NGUOI_DAN/T250.01_NGUOI_DAN_c6d871e2d39b.wav`
```text
[steady] Cuối cùng, cô đành nhận lời ông chủ khách sạn. Đêm ấy, Huyền tiếp một người khách làng chơi từ Bạc Liêu đến. Chuyện xảy ra thế nào… có lẽ chẳng cần kể thêm.
```

**`T250.02`** (`NGƯỜI DẪN` · nghỉ 0,85 s · ghi chú gốc: *Đêm đầu tiên*) -> `voice/locked-2026-12-27/NGUOI_DAN/T250.02_NGUOI_DAN_f2a811bbf3ff.wav`
```text
Chỉ biết sau đó, dưới gối Huyền có một tập giấy bạc. Tiền thật. Đủ để trả phòng, mua cơm, sống thêm ít ngày.
```

**`T250.03`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[quietly] → [hollow]` · ghi chú gốc: *Đêm đầu tiên*) -> `voice/locked-2026-12-27/NGUOI_DAN/T250.03_NGUOI_DAN_7e388d163078.wav`
```text
Cô nhìn tập tiền ấy… rồi khóc nức nở. Khóc như một đứa trẻ vừa làm vỡ món đồ quý nhất trong nhà. Biết có khóc đến mấy cũng chẳng thể làm nó lành lại.
```

**`T250.04`** (`NGƯỜI DẪN` · nghỉ 0,85 s · ghi chú gốc: *Đêm đầu tiên*) -> `voice/locked-2026-12-27/NGUOI_DAN/T250.04_NGUOI_DAN_5c0386e7773f.wav`
```text
Ngày trước, hai chiếc nhẫn kim cương của Tân, cô ném trả không tiếc. Bây giờ, một tập giấy bạc dưới gối, cô lại chẳng dám ném đi. Không phải vì cô đã hết lòng tự trọng.
```

**`T250.05`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[quietly]` · ghi chú gốc: *Đêm đầu tiên*) -> `voice/locked-2026-12-27/NGUOI_DAN/T250.05_NGUOI_DAN_6b5efe00b29c.wav`
```text
Mà vì ngày mai… cô vẫn phải ăn.
```

**`T251`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[tired, flat]` · ghi chú gốc: *Một tháng Nam kỳ*) -> `voice/locked-2026-12-27/NGUOI_DAN/T251_NGUOI_DAN_efd59a3424a5.wav`
```text
[flat] Tưởng có tiền rồi thì mọi chuyện sẽ dễ thở. Nhưng đời đâu có cho người ta yên nhanh thế. Có tiền ăn hôm nay, lại phải lo ngày mai.
```

**`T251.01`** (`NGƯỜI DẪN` · nghỉ 0,85 s · ghi chú gốc: *Một tháng Nam kỳ*) -> `voice/locked-2026-12-27/NGUOI_DAN/T251.01_NGUOI_DAN_b6a66af9ff4f.wav`
```text
Dư được chút ít, Huyền bắt đầu tính tiền tàu về Bắc. Tính xong lại tiếc. Đã lặn lội đến tận đây, chẳng lẽ chưa gặp Tân đã quay về?
```

**`T251.02`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[tired, flat]` · ghi chú gốc: *Một tháng Nam kỳ*) -> `voice/locked-2026-12-27/NGUOI_DAN/T251.02_NGUOI_DAN_e23ee2088141.wav`
```text
[flat] Thôi thì ở lại thêm ít bữa. Nhưng thêm ít bữa là thêm tiền phòng, tiền ăn. Đến khi Huyền chán ngán, quyết bụng trở về Hà Nội.
```

**`T251.03`** (`NGƯỜI DẪN` · nghỉ 0,85 s · ghi chú gốc: *Một tháng Nam kỳ*) -> `voice/locked-2026-12-27/NGUOI_DAN/T251.03_NGUOI_DAN_a758bc5344d4.wav`
```text
Thì tiền dành dụm cũng đã tiêu gần hết. Muốn về thì thiếu tiền. Kiếm được tiền lại muốn ở.
```

**`T251.04`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[tired, flat]` · ghi chú gốc: *Một tháng Nam kỳ*) -> `voice/locked-2026-12-27/NGUOI_DAN/T251.04_NGUOI_DAN_8c3ab39cd95f.wav`
```text
[tired, flat] Ở thêm thì lại hết tiền. Cứ thế, cô tự mắc vào một cái vòng luẩn quẩn. Thoắt một cái, Huyền đã ở Nam Kỳ tròn một tháng.
```

**`T251.05`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[hollow]` · ghi chú gốc: *Một tháng Nam kỳ*) -> `voice/locked-2026-12-27/NGUOI_DAN/T251.05_NGUOI_DAN_fc8c66dfa2fa.wav`
```text
Một tháng trước, cô đến đây để tìm Tân. Một tháng sau, việc khó nhất lại là tìm đường về cho chính mình.
```

**`T252`** (`NGƯỜI DẪN` · nghỉ 0,85 s · ghi chú gốc: *Lần thứ ba*) -> `voice/locked-2026-12-27/NGUOI_DAN/T252_NGUOI_DAN_26e02d10210c.wav`
```text
Đêm đầu tiên, Huyền đã tự thề, chỉ một lần này thôi. Đời người ai chẳng có lúc sa cơ. Qua được cơn khốn khó này, cô sẽ không bao giờ phải làm thế nữa.
```

**`T252.01`** (`NGƯỜI DẪN` · nghỉ 0,85 s · ghi chú gốc: *Lần thứ ba*) -> `voice/locked-2026-12-27/NGUOI_DAN/T252.01_NGUOI_DAN_9e7b69eca9be.wav`
```text
Nhưng tiền lại hết. Mà ông chủ khách sạn thì vẫn ở đấy. Khách làng chơi vẫn có.
```

**`T252.02`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[tired, flat]` · ghi chú gốc: *Lần thứ ba*) -> `voice/locked-2026-12-27/NGUOI_DAN/T252.02_NGUOI_DAN_ded6beea3c34.wav`
```text
[flat] Chỉ có đường thoát là chưa thấy đâu. Thế là có lần thứ hai. Lần này, Huyền lại tự dặn mình, lần cuối.
```

**`T252.03`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[hollow]` · ghi chú gốc: *Lần thứ ba*) -> `voice/locked-2026-12-27/NGUOI_DAN/T252.03_NGUOI_DAN_90db7d099d5f.wav`
```text
Nhưng rồi đến lần thứ ba. Cái câu lần cuối ấy, chính cô cũng không còn tin nổi nữa. Đời đáng sợ ở chỗ đó.
```

**`T252.04`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[quietly] → [hollow]` · ghi chú gốc: *Lần thứ ba*) -> `voice/locked-2026-12-27/NGUOI_DAN/T252.04_NGUOI_DAN_42c6eba4acb0.wav`
```text
Có những việc lần đầu làm, người ta xấu hổ đến không dám nhìn lại mình. Lần thứ hai, còn biết tự trách. [hollow] Nhưng đến lần thứ ba, điều từng khiến người ta đau đớn lại bắt đầu trở nên quen thuộc.
```

**`T252.05`** (`NGƯỜI DẪN` · nghỉ 0,85 s · ghi chú gốc: *Lần thứ ba*) -> `voice/locked-2026-12-27/NGUOI_DAN/T252.05_NGUOI_DAN_eafdc0d7d323.wav`
```text
Người ta vẫn nói, có công mài sắt, có ngày nên kim. Chỉ tiếc, Huyền đang bị cuộc đời mài theo một cách mà cô chưa từng mong muốn.
```

**`T252.06`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[quietly]` · ghi chú gốc: *Hook đảo góc nhìn*) -> `voice/locked-2026-12-27/NGUOI_DAN/T252.06_NGUOI_DAN_ec41941bd462.wav`
```text
Lần đầu, Huyền khóc. Lần thứ hai, cô còn tự hứa đây sẽ là lần cuối. Đến lần thứ ba… cô chẳng buồn hứa nữa.
```

**`T252.07`** (`NGƯỜI DẪN` · nghỉ 0,85 s · ghi chú gốc: *Hook đảo góc nhìn*) -> `voice/locked-2026-12-27/NGUOI_DAN/T252.07_NGUOI_DAN_43d4120c2571.wav`
```text
Tân vẫn biệt tăm. Tiền bạc kiếm được rồi lại hết. Một tháng ở Nam Kỳ đã trôi qua.
```

**`T252.08`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[measured]` · ghi chú gốc: *Hook đảo góc nhìn*) -> `voice/locked-2026-12-27/NGUOI_DAN/T252.08_NGUOI_DAN_d99684ac4b16.wav`
```text
[measured] Huyền từng nghĩ mình vào đây để đuổi theo một người đàn ông. Nhưng đến lúc này, có lẽ chính cô cũng không ngờ. Người đàn ông ấy đã không còn là điều đáng sợ nhất.
```

**`T252.09`** (`NGƯỜI DẪN` · nghỉ 1,60 s · `[low, steady]` · ghi chú gốc: *Hook đảo góc nhìn*) -> `voice/locked-2026-12-27/NGUOI_DAN/T252.09_NGUOI_DAN_80c64ed03445.wav`
```text
[steady] Đáng sợ hơn là nếu ngày mai Tân bất ngờ xuất hiện trước mặt… liệu Huyền còn muốn đi theo hắn nữa không?
```

### `SC-15` — Về Bắc · `T260–T260.34`
**Cổng ngữ cảnh 5 lớp (`voice-director`):**
- *1. Không gian & mic:* Bến tàu/toa về Bắc (`T260–T260.06`) → ngã ba Hà Nội chiều muộn (`T260.07–T260.26`) → căn phòng đèn dầu mở khung hiện tại (`T260.32–T260.34`, hạ gần `hushed`).
- *2. Thể loại / Safe zone:* Chín chắn, đau rát, tỉnh táo; chỉ 1–2 nét mỉa khô rất sắc về sự bất công (`T260`, `T260.31` — *đời có bao giờ ký giấy công bằng*).
- *3. Tâm lý, muốn/giấu & arc:* Huyền còn muốn làm lại nhưng tê liệt bởi nỗi sợ trước hai cánh cửa chưa đóng; không oán trách ồn ào.
- *4. POV / trích lời trực tiếp:* Người kể nối mạch quá khứ thẳng về hiện tại bên hai chai bia cạn (`T260.32–T260.34`).
- *5. Bàn giao `06`/`06b` & `stability`:* Cảng biển `SFX-122`, còi tàu `SFX-123`, `BGM-45` mảnh hồi tưởng 2 cửa cũ, jazz `SFX-96` vào dần từ `KF07`; target `stability=0.50` (`T260.20=0.44`, `T260.31=0.54`).
- **Diễn xuất:** Đọc như bước chân mệt quay về thành phố cũ; mỗi chặng cửa nghỉ gọn rõ. *(Cấm lặp: Không sến, không kết tội ồn ào; giữ nhịp đều đau rát.)*
- **Âm thanh / nhịp cảnh:** Cảng biển sương mù `SFX-122`, tàu về Bắc `SFX-100`/`SFX-115` (còi đêm `SFX-123`), phố Hà Nội chiều khô `SFX-93`/`SFX-69`, jazz xa từ `KF07` (`SFX-96`), phòng đèn dầu `SFX-92` *(đồng bộ `06b` — bỏ `SFX-88` mưa ướt sai bối cảnh)*.

**`T260`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[measured] → [dryly]` · ghi chú gốc: *Tân đi Pháp*) -> `voice/locked-2026-12-27/NGUOI_DAN/T260_NGUOI_DAN_76cf677a550d.wav`
```text
[measured] Cuối cùng, Huyền cũng có tin chắc chắn về Tân. Hắn đã rời Vọng Các, xuống tàu sang Pháp. [dryly] Văn minh lắm.
```

**`T260.02`** (`NGƯỜI DẪN` · nghỉ 0,85 s · ghi chú gốc: *Chuyến tàu trở về*) -> `voice/locked-2026-12-27/NGUOI_DAN/T260.02_NGUOI_DAN_d195b9f189d7.wav`
```text
Vậy là hết. Không còn địa chỉ nào để hỏi, không còn khách sạn nào để tìm. Cũng chẳng còn chuyến xe nào đáng để đuổi theo.
```

**`T260.03`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[flat]` · ghi chú gốc: *Chuyến tàu trở về*) -> `voice/locked-2026-12-27/NGUOI_DAN/T260.03_NGUOI_DAN_c426c3663883.wav`
```text
[flat] Huyền lên tàu trở về Bắc. Tiếng bánh sắt nghiến đều trên đường ray. Ngoài cửa sổ, những cánh đồng nối nhau chạy lùi về phía sau.
```

**`T260.04`** (`NGƯỜI DẪN` · nghỉ 0,85 s · ghi chú gốc: *Chuyến tàu trở về*) -> `voice/locked-2026-12-27/NGUOI_DAN/T260.04_NGUOI_DAN_5e72f945af32.wav`
```text
Hết những mái nhà thấp lại đến những nhà ga xa lạ. Đêm xuống, ánh đèn trong toa hắt lên gương mặt mệt mỏi của Huyền. Cô ngồi nép một góc, chiếc va ly nhỏ đặt bên chân.
```

**`T260.05`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[quietly] → [thoughtful]` · ghi chú gốc: *Chuyến tàu trở về*) -> `voice/locked-2026-12-27/NGUOI_DAN/T260.05_NGUOI_DAN_14388a654d8e.wav`
```text
Thỉnh thoảng, tiếng còi tàu rít lên giữa khoảng đồng vắng khiến cô giật mình ngước nhìn. [thoughtful] Ngày vào Nam, cô còn mang theo hy vọng gặp lại Tân. Ngày trở về, hy vọng ấy đã tắt.
```

**`T260.06`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[steady]` · ghi chú gốc: *Chuyến tàu trở về*) -> `voice/locked-2026-12-27/NGUOI_DAN/T260.06_NGUOI_DAN_12dd2eabf26f.wav`
```text
[steady] Nhưng Huyền chưa muốn buông xuôi. Cô vẫn muốn làm lại cuộc đời.
```

**`T260.07`** (`NGƯỜI DẪN` · nghỉ 0,85 s · ghi chú gốc: *Hà Nội ngày trở lại*) -> `voice/locked-2026-12-27/NGUOI_DAN/T260.07_NGUOI_DAN_0e44f14c2fe8.wav`
```text
Rồi Hà Nội hiện ra. Tiếng tàu chậm dần, tiếng người gọi nhau trên sân ga mỗi lúc một rõ. Những chiếc xe kéo đứng đợi ngoài đường.
```

**`T260.08`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[quietly]` · ghi chú gốc: *Hà Nội ngày trở lại*) -> `voice/locked-2026-12-27/NGUOI_DAN/T260.08_NGUOI_DAN_adb22fe6a404.wav`
```text
Phố xá vẫn đông đúc, tiếng giày, tiếng bánh xe, tiếng rao hàng chen nhau giữa buổi chiều. Huyền bước xuống tàu, mang theo chiếc va ly nhỏ. Thành phố vẫn quen thuộc đến từng con phố, từng mái nhà.
```

**`T260.09`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[thoughtful]` · ghi chú gốc: *Hà Nội ngày trở lại*) -> `voice/locked-2026-12-27/NGUOI_DAN/T260.09_NGUOI_DAN_d252ceecce3a.wav`
```text
[thoughtful] Nhưng cô lại thấy mình như một người xa lạ… Ngày trước, Huyền đi giữa Hà Nội với danh phận bà tham tá Kim. Được chồng đưa đi dự tiệc, được người ta chào hỏi, có một mái nhà để trở về.
```

**`T260.10`** (`NGƯỜI DẪN` · nghỉ 0,85 s · ghi chú gốc: *Hà Nội ngày trở lại*) -> `voice/locked-2026-12-27/NGUOI_DAN/T260.10_NGUOI_DAN_269dab4d9fe8.wav`
```text
Giờ đây, cô vẫn đứng trên những con phố ấy, nhưng chẳng biết nên đi về đâu. Bởi ở Hà Nội, Huyền còn hai nơi có thể tìm đến. Một là nhà chồng.
```

**`T260.11`** (`NGƯỜI DẪN` · nghỉ 0,85 s · ghi chú gốc: *Hà Nội ngày trở lại*) -> `voice/locked-2026-12-27/NGUOI_DAN/T260.11_NGUOI_DAN_1b5e2b6c6a46.wav`
```text
Hai là nhà cha mẹ đẻ.
```

**`T260.12`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[quietly] → [flat]` · ghi chú gốc: *Nhà chồng*) -> `voice/locked-2026-12-27/NGUOI_DAN/T260.12_NGUOI_DAN_3e28b8edf833.wav`
```text
Nghĩ đến nhà chồng, Huyền nhớ ngay căn phòng lầu ngày trước, những bộ áo đẹp. Những bữa tiệc mà Kim từng đưa cô đi dự. [flat] Nhưng rồi ký ức ấy lại nhường chỗ cho xó bếp, chiếc giường riêng.
```

**`T260.13`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[flat]` · ghi chú gốc: *Nhà chồng*) -> `voice/locked-2026-12-27/NGUOI_DAN/T260.13_NGUOI_DAN_b033562f1b56.wav`
```text
[flat] Những bữa cơm ăn cùng người hầu và những đêm phải chờ đến bốn giờ sáng để mở cửa cho chồng. Cô nhớ cả sự im lặng của Kim. Ông đi qua cô như đi qua một món đồ trong nhà.
```

**`T260.14`** (`NGƯỜI DẪN` · nghỉ 0,85 s · ghi chú gốc: *Nhà chồng*) -> `voice/locked-2026-12-27/NGUOI_DAN/T260.14_NGUOI_DAN_95d29a2f6935.wav`
```text
Chẳng mắng, chẳng hỏi, cũng chẳng buồn nhìn. Trở về đó ư? Huyền không biết Kim sẽ đối xử với mình thế nào.
```

**`T260.15`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[quietly]` · ghi chú gốc: *Nhà chồng*) -> `voice/locked-2026-12-27/NGUOI_DAN/T260.15_NGUOI_DAN_517d62e3793a.wav`
```text
Nhưng chỉ nghĩ đến chuyện phải bước vào căn nhà ấy, cô đã thấy lòng chùn xuống.
```

**`T260.16`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[flatly]` · ghi chú gốc: *Nhà cha mẹ*) -> `voice/locked-2026-12-27/NGUOI_DAN/T260.16_NGUOI_DAN_a31b6cacecc2.wav`
```text
[flatly] Còn nhà cha mẹ? Huyền nhớ lần cuối mình về thăm. Cha chỉ lườm một cái rồi quay đi.
```

**`T260.17`** (`NGƯỜI DẪN` · nghỉ 0,85 s · ghi chú gốc: *Nhà cha mẹ*) -> `voice/locked-2026-12-27/NGUOI_DAN/T260.17_NGUOI_DAN_bcc31fff0583.wav`
```text
Mẹ không hỏi lấy một lời. Người chị gọi cô xuống bếp, khẽ hỏi hai vợ chồng ăn ở ra sao. Huyền đã cố nói rằng chẳng có chuyện gì.
```

**`T260.18`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[quietly]` · ghi chú gốc: *Nhà cha mẹ*) -> `voice/locked-2026-12-27/NGUOI_DAN/T260.18_NGUOI_DAN_fe3cdbe7a94d.wav`
```text
Nhưng nước mắt lại rơi xuống trước khi cô kịp giấu. Lần ấy, cô đã vội vã ra về như người đi trốn. Giờ nếu trở lại, cô sẽ nói gì?
```

**`T260.19`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[hesitant]` · ghi chú gốc: *Nhà cha mẹ*) -> `voice/locked-2026-12-27/NGUOI_DAN/T260.19_NGUOI_DAN_ea13c1fde135.wav`
```text
[hesitant] Rằng mình đã bỏ nhà vào Nam tìm Tân? Rằng đã đi khắp nơi mà không gặp được hắn? Hay kể cả những chuyện ở khách sạn Sài Gòn?
```

**`T260.21`** (`NGƯỜI DẪN` · nghỉ 0,85 s · ghi chú gốc: *Quãng đường khó nhất*) -> `voice/locked-2026-12-27/NGUOI_DAN/T260.21_NGUOI_DAN_115d6429438a.wav`
```text
Huyền đứng giữa Hà Nội, lòng ngổn ngang. Ngoài phố, người xe vẫn qua lại. Ai có việc nấy, chẳng ai biết người đàn bà mang chiếc va ly nhỏ kia đang phải lựa chọn điều gì.
```

**`T260.22`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[thoughtful]` · ghi chú gốc: *Quãng đường khó nhất*) -> `voice/locked-2026-12-27/NGUOI_DAN/T260.22_NGUOI_DAN_e4965cdc4514.wav`
```text
[thoughtful] Nghĩ cũng lạ. Cô từng dám một mình đi từ Hà Nội vào Sài Gòn, rồi sang Ăng-co, Nam Vang, lại quay về. Dám đuổi theo một người đàn ông qua bao miền đất lạ.
```

**`T260.23`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[quietly] → [steady]` · ghi chú gốc: *Quãng đường khó nhất*) -> `voice/locked-2026-12-27/NGUOI_DAN/T260.23_NGUOI_DAN_9089851548ee.wav`
```text
Vậy mà quãng đường từ ngoài phố bước vào nhà mình, cô lại không đủ gan đi hết. [steady] Không ai biết nếu Huyền tìm về, Kim hay cha mẹ sẽ đối xử với cô ra sao. Bởi cô đã không thử.
```

**`T260.24`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[low, steady]` · ghi chú gốc: *Quãng đường khó nhất*) -> `voice/locked-2026-12-27/NGUOI_DAN/T260.24_NGUOI_DAN_92da2941d1c4.wav`
```text
[steady] Hai cánh cửa ấy chưa hề đóng trước mặt cô… Chính nỗi sợ đã khiến Huyền không dám gõ.
```

**`T260.25`** (`NGƯỜI DẪN` · nghỉ 0,85 s · ghi chú gốc: *Cánh cửa thứ ba*) -> `voice/locked-2026-12-27/NGUOI_DAN/T260.25_NGUOI_DAN_834a4b19ab9f.wav`
```text
Chiều muộn dần. Những ngọn đèn bắt đầu sáng trên phố. Tiếng xe kéo thưa đi, nhường chỗ cho tiếng bước chân và những cuộc trò chuyện vọng ra từ các căn nhà ven đường.
```

**`T260.26`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[flatly]` · ghi chú gốc: *Cánh cửa thứ ba*) -> `voice/locked-2026-12-27/NGUOI_DAN/T260.26_NGUOI_DAN_337aa6f83ac5.wav`
```text
[flatly] Huyền vẫn phải tìm một nơi để đi. Cuối cùng, cô không trở về nhà chồng, cũng chẳng tìm đến cha mẹ. Cô rẽ sang một con phố khác, tìm đến bà ấm, bà chủ to béo ở phố đèn đỏ.
```

**`T260.27`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[flat]` · ghi chú gốc: *Cánh cửa thứ ba*) -> `voice/locked-2026-12-27/NGUOI_DAN/T260.27_NGUOI_DAN_3ca910c8a678.wav`
```text
[flat] Từ đó, cuộc đời Huyền tiếp tục trôi nổi trong chốn giang hồ. Có lúc lên voi, xuống chó. Có phút sướng đến ứa nước mắt, khổ lại phải cười sằng sặc.
```

**`T260.28`** (`NGƯỜI DẪN` · nghỉ 0,85 s · ghi chú gốc: *Cánh cửa thứ ba*) -> `voice/locked-2026-12-27/NGUOI_DAN/T260.28_NGUOI_DAN_0cb842a443f0.wav`
```text
Người đàn bà từng muốn làm lại cuộc đời. Cuối cùng vẫn chưa tìm được đường trở về với cuộc đời ấy.
```

**`T260.29`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[conversational] → [curious]` · ghi chú gốc: *Đời không công bằng*) -> `voice/locked-2026-12-27/NGUOI_DAN/T260.29_NGUOI_DAN_9faa44f8fe5c.wav`
```text
[conversational] Đến đây, tôi đoán không ít quý vị sẽ thấy khó chịu. Tôi cũng thế. [curious] Chẳng lẽ sau bao nhiêu chuyện, Huyền vẫn không được làm lại cuộc đời?
```

**`T260.30`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[flatly]` · ghi chú gốc: *Đời không công bằng*) -> `voice/locked-2026-12-27/NGUOI_DAN/T260.30_NGUOI_DAN_f1a1e30aecc1.wav`
```text
[flatly] Tân thì sang Pháp. Kim vẫn ở nhà. Còn Huyền, từ bà tham tá thành gái giang hồ.
```

**`T260.31`** (`NGƯỜI DẪN` · nghỉ 1,20 s · `[flatly]` · ghi chú gốc: *Đời không công bằng*) -> `voice/locked-2026-12-27/NGUOI_DAN/T260.31_NGUOI_DAN_f2d1a93c3ca3.wav`
```text
[flatly] Nghe có công bằng không? Không… Nhưng đời có bao giờ ký giấy cam kết sẽ công bằng với ai đâu.
```

**`T260.32`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[measured] → [softly]` · ghi chú gốc: *Trở lại căn phòng*) -> `voice/locked-2026-12-27/NGUOI_DAN/T260.32_NGUOI_DAN_66e6446d890d.wav`
```text
[measured] Nhưng khoan đã. Đó mới chỉ là những dòng cuối cùng trong cuốn nhật ký ấy, cuốn Huyền gọi là quyển vở. [softly] Tiếng phố Hà Nội của những năm tháng ấy dường như lùi xa.
```

**`T260.33`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[low tone]` · ghi chú gốc: *Trở lại căn phòng*) -> `voice/locked-2026-12-27/NGUOI_DAN/T260.33_NGUOI_DAN_3b9b63b19209.wav`
```text
Thay vào đó là căn phòng nhỏ dưới ánh đèn dầu héo hắt, hai chai bia đã cạn và quyển vở nằm bên gối. Người đàn bà mà chúng ta vừa theo chân qua bao nhiêu biến cố. Giờ đang ngồi ngay trước mặt người kể chuyện.
```

**`T260.34`** (`NGƯỜI DẪN` · nghỉ 1,20 s · `[low, steady]` · ghi chú gốc: *Trở lại căn phòng*) -> `voice/locked-2026-12-27/NGUOI_DAN/T260.34_NGUOI_DAN_addfa39c3622.wav`
```text
[steady] Và câu chuyện của cô, vẫn chưa thực sự kết thúc… vì quyển vở ấy, sắp được đem ra trước người đời.
```

### `SC-16` — Quyển vở · `T300.901–T306.05` [NO-HUMOR ZONE]
**Cổng ngữ cảnh 5 lớp (`voice-director`):**
- *1. Không gian & mic:* Căn phòng nhỏ đèn dầu héo hắt đêm khuya, nối trực tiếp `SC-01` (rất gần mic, `hushed`/`quietly`/`softly`, hơi mệt nhẹ nhõm).
- *2. Thể loại / Safe zone:* **`[NO-HUMOR ZONE]` TOÀN CẢNH** (0 hài/cười/mỉa).
- *3. Tâm lý, muốn/giấu & arc:* Huyền không còn phòng thủ gay gắt — điềm tĩnh, hơi mệt mà nhẹ lòng khi có người lắng nghe; Quý bối rối hụt hẫng; Người kể trân trọng thật.
- *4. POV / trích lời trực tiếp:* Người kể ở ngôi thứ nhất *tôi* cầm cuốn vở, hạ hẳn sắc châm biếm.
- *5. Bàn giao `06`/`06b` & `stability`:* **0 score**, chỉ room tone `−44 LUFS`, `SFX-96` tan dần, quyển vở `SFX-80`, thuốc lào `SFX-117`; target `stability=0.44` (`T300=0.42`, `T302=0.40`).
- **Diễn xuất:** Thấp, gần, chậm; đối xứng ấm/lạnh với `SC-01`. *(Cấm lặp: CẤM tag cười/mỉa; không diễn Huyền suy sụp hay van xin.)*
- **Âm thanh / nhịp cảnh:** Đêm tĩnh, đèn đỏ xa rất nhỏ, giấy vở lật khẽ.

**`T300.901`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[low tone]` · ghi chú gốc: *CH-9 tả cảnh*) -> `voice/locked-2026-12-27/NGUOI_DAN/T300.901_NGUOI_DAN_dcd2498ed66f.wav`
```text
Đêm đã khuya. Chúng tôi lại ở trong căn phòng đèn đỏ ở Hà Nội, quyển vở nằm bên gối Huyền.
```

**`T300`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[flat]` · ghi chú gốc: *Hết chuyện*) -> `voice/locked-2026-12-27/NGUOI_DAN/T300_NGUOI_DAN_4eec0deca040.wav`
```text
[flat] Huyền uể oải bỏ quyển vở xuống cạnh gối… Nhọc mệt ngồi lên, rót nước uống. Hai chai bia đều không còn một giọt.
```

**`T300.01`** (`NGƯỜI DẪN` · nghỉ 0,75 s · ghi chú gốc: *Hết chuyện*) -> `voice/locked-2026-12-27/NGUOI_DAN/T300.01_NGUOI_DAN_e3a103714423.wav`
```text
Ngọn đèn dầu lạc chiếu thứ ánh sáng héo hắt. Tôi nằm lặng im, nhắm mắt lại để nghĩ ngợi cho thỏa chí.
```

**`T301`** (`QUÝ` · nghỉ 0,55 s · `[hesitant]`) -> `voice/locked-2026-12-27/QUY/T301_QUY_b162ca10b1cf.wav`
```text
[hesitant] Chỉ mới có thế thôi à, em? Thế là hết à, hở em?
```

**`T302`** (`HUYỀN` · nghỉ 0,65 s · `[calm, weary]`) -> `voice/locked-2026-12-27/HUYEN/T302_HUYEN_5c9f90d4d078.wav`
```text
[calm, weary] Em muốn viết nữa… nhưng đã lâu chưa có thời giờ.
```

**`T302.01`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[softly] → [thoughtful]` · ghi chú gốc: *Im lặng*) -> `voice/locked-2026-12-27/NGUOI_DAN/T302.01_NGUOI_DAN_1b3afd5c7f80.wav`
```text
[gentle, reflective] Tôi khép quyển vở lại. Trong căn phòng nhỏ, không ai nói gì. [thoughtful] Có những chuyện, nghe xong người ta không biết nên trách, nên thương, hay nên nói một lời gì khác.
```

**`T303`** (`NGƯỜI DẪN` · nghỉ 0,75 s · ghi chú gốc: *Cảm ơn*) -> `voice/locked-2026-12-27/NGUOI_DAN/T303_NGUOI_DAN_6da5034f81a0.wav`
```text
Tôi cầm lấy quyển vở, giở đi giở lại. Đời Huyền, gần cả một đời của Huyền… đã thu gọn trong tập vật liệu mỏng mảnh ấy.
```

**`T303.01`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[warmly]` · ghi chú gốc: *Cảm ơn*) -> `voice/locked-2026-12-27/NGUOI_DAN/T303.01_NGUOI_DAN_b55a6c1b5ba3.wav`
```text
[warmly] Tôi hút một hơi thuốc lào khoan khoái, rồi trịnh trọng nói. Huyền ơi, xin cảm ơn em.
```

**`T304`** (`HUYỀN` · nghỉ 0,55 s · `[confused]`) -> `voice/locked-2026-12-27/HUYEN/T304_HUYEN_91eafef933c3.wav`
```text
[confused] Ơ hay? Vì lẽ gì mà anh cảm ơn?
```

**`T305`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[warmly] → [low, steady]`) -> `voice/locked-2026-12-27/NGUOI_DAN/T305_NGUOI_DAN_1381e12651f9.wav`
```text
[warmly] Cảm ơn về thiên bút ký em đưa cho đọc. Về câu chuyện em vui lòng kể. [steady] Và nhất là về lòng thật thà ít có mà em cho hai người này được hưởng.
```

**`T306`** (`HUYỀN` · nghỉ 0,75 s · `[cool, poised] → [calm, weary]`) -> `voice/locked-2026-12-27/HUYEN/T306_HUYEN_9d1afcd55c6c.wav`
```text
[cool, poised] Thế mà cũng gọi là ơn với huệ. Anh rõ khéo thêu dệt cho quá nặng tình. [calm, weary] Em muốn đem dùng những sự từng trải của em.
```

**`T306.01`** (`HUYỀN` · nghỉ 0,75 s) -> `voice/locked-2026-12-27/HUYEN/T306.01_HUYEN_de541d2d7a06.wav`
```text
Cho nên mới chịu khó viết vào đây cả cuộc đời mình. Đã viết thì không phải để giữ làm của riêng. Hay để cho con cháu sau này cúng cơm.
```

**`T306.02`** (`HUYỀN` · nghỉ 0,75 s · `[gentle, close]`) -> `voice/locked-2026-12-27/HUYEN/T306.02_HUYEN_54392b8b2865.wav`
```text
[gentle, close] Thế thì em phải cảm ơn anh mới là hợp lý chứ.
```

**`T306.025`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[thoughtful] → [low, steady]` · ghi chú gốc: *Va ly*) -> `voice/locked-2026-12-27/NGUOI_DAN/T306.025_NGUOI_DAN_f1098d47ba79.wav`
```text
[thoughtful] Dưới gầm giường, chiếc va ly nhỏ vẫn nằm đó. Trong va ly, áo trắng đã ngả màu, giày cao gót đầu tiên mòn gót, khăn tay rỗng. [steady] Chỉ còn quyển vở là giữ đúng tên Huyền.
```

**`T306.03`** (`NGƯỜI DẪN` · nghỉ 0,85 s · ghi chú gốc: *Quyển vở*) -> `voice/locked-2026-12-27/NGUOI_DAN/T306.03_NGUOI_DAN_eee2eec48201.wav`
```text
Huyền nói thế rồi im lặng. Quyển vở nằm giữa chúng tôi, mỏng đến mức tưởng như chẳng chứa được bao nhiêu chuyện. Vậy mà trong ấy có cả một đời người.
```

**`T306.04`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[gentle, reflective]` · ghi chú gốc: *Quyển vở*) -> `voice/locked-2026-12-27/NGUOI_DAN/T306.04_NGUOI_DAN_508aae41aceb.wav`
```text
[gentle, reflective] Một đời từng được nâng niu, từng lầm lỡ, từng kiêu hãnh. Rồi từng phải cúi đầu trước miếng ăn.
```

**`T306.05`** (`NGƯỜI DẪN` · nghỉ 1,20 s · `[softly] → [thoughtful]` · ghi chú gốc: *Quyển vở*) -> `voice/locked-2026-12-27/NGUOI_DAN/T306.05_NGUOI_DAN_f6a5ef00952f.wav`
```text
[gentle, reflective] Tôi không biết sau đêm ấy Huyền sẽ đi đâu, hay cuộc đời cô rồi sẽ ra sao. [thoughtful] Nhưng ít nhất, đêm nay… có người đã nghe cô kể hết câu chuyện của mình.
```

### `SC-17` — Công bố · `T320–T327.01`
**Cổng ngữ cảnh 5 lớp (`voice-director`):**
- *1. Không gian & mic:* Cùng căn phòng đèn dầu khuya, đối diện sát bàn (rõ chữ, điềm đạm, không hùng biện).
- *2. Thể loại / Safe zone:* Nghiêm tĩnh, trao gửi thẳng thắn; 0 humor.
- *3. Tâm lý, muốn/giấu & arc:* Huyền hiểu giá trị thật của câu chuyện, buông gánh nặng (`T325`); Quý lặng đi khi hình tượng Nàng Thơ bắt đầu nứt (`T327.01`).
- *4. POV / trích lời trực tiếp:* Người kể nói trực diện, mộc mạc lý do giữ đúng phần nguồn gốc dẫn đến trụy lạc.
- *5. Bàn giao `06`/`06b` & `stability`:* **0 score**, chỉ `SFX-28` lật trang, `SFX-32` đồng hồ xa, `SFX-117` thuốc lào phụ; target `stability=0.46` (`T325=0.42`, `T327.01=0.46`).
- **Diễn xuất:** Rất gọn, tiết chế, không thừa hơi. *(Cấm lặp: Không lên giọng hùng hồn kiểu tuyên ngôn.)*
- **Âm thanh / nhịp cảnh:** Room tone đêm đèn đỏ rất khẽ, quyển vở đặt xuống bàn.

**`T320`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[steady]` · ghi chú gốc: *Lấy vở*) -> `voice/locked-2026-12-27/NGUOI_DAN/T320_NGUOI_DAN_2583ccc05464.wav`
```text
[steady] Thế thì anh lấy thiên ký ức này ngay bây giờ.
```

**`T321`** (`HUYỀN` · nghỉ 0,55 s · `[hesitant]`) -> `voice/locked-2026-12-27/HUYEN/T321_HUYEN_13f808ac3eb5.wav`
```text
[hesitant] Ấy, để em viết nốt đã rồi nhờ anh sau.
```

**`T322`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[low, steady]`) -> `voice/locked-2026-12-27/NGUOI_DAN/T322_NGUOI_DAN_056b7fc06326.wav`
```text
[steady] Không cần. Vì thế này là đủ lắm.
```

**`T323`** (`HUYỀN` · nghỉ 0,55 s · `[curious]`) -> `voice/locked-2026-12-27/HUYEN/T323_HUYEN_872fcc4c34e9.wav`
```text
[curious] Vì rằng viết nữa, có lẽ sẽ là thừa? Thì nào em đã viết nốt đoạn đời từ khi đã trụy lạc cho đến bây giờ đâu?
```

**`T324`** (`NGƯỜI DẪN` · nghỉ 0,85 s · ghi chú gốc: *Đủ rồi*) -> `voice/locked-2026-12-27/NGUOI_DAN/T324_NGUOI_DAN_728bf114849e.wav`
```text
Đối với thiên hạ, đời một người như em. Đương ở chốn yên lành mà vào nơi chông gai. Chỉ có đoạn ấy là đáng nói thôi.
```

**`T324.01`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[low, steady]` · ghi chú gốc: *Đủ rồi*) -> `voice/locked-2026-12-27/NGUOI_DAN/T324.01_NGUOI_DAN_129ca2f24e13.wav`
```text
[steady] Tại sao con nhà tử tế hẳn hoi, con nhà quý phái nữa. Mà rồi đến nỗi trụy lạc. Người đời chỉ cần biết rõ những nguyên nhân ấy.
```

**`T324.02`** (`NGƯỜI DẪN` · nghỉ 0,85 s · ghi chú gốc: *Đủ rồi*) -> `voice/locked-2026-12-27/NGUOI_DAN/T324.02_NGUOI_DAN_6810ffa43873.wav`
```text
Chứ một quyển sách tả một đời trụy lạc. Kể từ lúc trụy lạc trở đi. Thiết tưởng chẳng có ích gì cho đời.
```

**`T324.10`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[thoughtful] → [warmly]` · ghi chú gốc: *Hiểu ra*) -> `voice/locked-2026-12-27/NGUOI_DAN/T324.10_NGUOI_DAN_b4c90cf87fdd.wav`
```text
[thoughtful] Huyền nhìn quyển vở, rồi nhìn tôi. Có lẽ đến lúc ấy, cô mới hiểu điều tôi muốn làm không phải là đem những chuyện riêng tư của cô ra mua vui cho thiên hạ. [warmly] Mà là để người đời biết, một người đàn bà đã đi đến bước đường này như thế nào.
```

**`T325`** (`HUYỀN` · nghỉ 0,75 s · `[calm, weary] → [cool, poised]`) -> `voice/locked-2026-12-27/HUYEN/T325_HUYEN_41390b063b85.wav`
```text
[calm, weary] Thế thì em hiểu ra rồi. Trước kia tưởng còn phải ghi chép nữa. Em thấy phiền lắm. Không biết đến bao giờ mới là xong quyển sách. [cool, poised] Vâng, thế thì anh cứ cầm về.
```

**`T326`** (`HUYỀN` · nghỉ 0,75 s) -> `voice/locked-2026-12-27/HUYEN/T326_HUYEN_a1f684022526.wav`
```text
Vậy nhờ anh sửa đổi, thêm bớt, xếp đặt sao cho thành ra nghe được. Rồi cứ việc công bố nó lên. Chỉ yêu cầu anh có thế.
```

**`T327`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[low, steady]`) -> `voice/locked-2026-12-27/NGUOI_DAN/T327_NGUOI_DAN_9ef59a915253.wav`
```text
[steady] Điều ấy, em không phải dặn. Vả cũng không phải sửa mấy tí.
```

**`T327.01`** (`NGƯỜI DẪN` · nghỉ 1,20 s · `[low tone]` · ghi chú gốc: *Quý im lặng*) -> `voice/locked-2026-12-27/NGUOI_DAN/T327.01_NGUOI_DAN_9ddad2c42f33.wav`
```text
Quý im lặng nhìn quyển vở. Hắn không nói gì. Nhưng gương mặt hắn… đã khác lúc đầu đêm.
```

### `SC-18` — Quý bạc · `T332.901–T335.02` [NO-HUMOR ZONE]
**Cổng ngữ cảnh 5 lớp (`voice-director`):**
- *1. Không gian & mic:* Phòng đèn đỏ 4 giờ sáng mưa phùn gió bấc, Huyền vắng mặt (lạnh, thưa, cận tiếng mưa hiên).
- *2. Thể loại / Safe zone:* **`[NO-HUMOR ZONE]` TOÀN CẢNH** (cấm cười/mỉa Quý ở đây — bookend chiếc mũ cần sự lạnh lẽo cay đắng thật).
- *3. Tâm lý, muốn/giấu & arc:* Quý nguội lạnh tự biện hộ (`T334`); Người kể chán ghét thẳng nhưng kiềm chế (`[quietly, bitter]`, `[flatly]`).
- *4. POV / trích lời trực tiếp:* Giữ trọn sự phũ phàng ở hành động phủi bụi đội mũ và bài thơ không lấy ra nữa.
- *5. Bàn giao `06`/`06b` & `stability`:* **0 score**, mưa phùn `SFX-87`, chuông 4h `SFX-126`, nhặt mũ `SFX-74`; target `stability=0.52` (`T334=0.55`, `T335.02=0.46`).
- **Diễn xuất:** Điềm tĩnh, hơi xa, đóng gọn tuyến Nàng Thơ. *(Cấm lặp: CẤM tag cười/mỉa Quý ở đây — bookend chiếc mũ cần sự nghiêm tĩnh cay đắng.)*
- **Âm thanh / nhịp cảnh:** Room tone đêm, tiếng mũ phủi bụi rất khẽ.

**`T332.901`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[low tone]` · ghi chú gốc: *CH-9 tả cảnh*) -> `voice/locked-2026-12-27/NGUOI_DAN/T332.901_NGUOI_DAN_f1a15a972cc0.wav`
```text
Huyền xuống nhà dưới, sai pha nước. Trong phòng chỉ còn Quý và tôi.
```

**`T332`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[quietly]` · ghi chú gốc: *Đêm ấy*) -> `voice/locked-2026-12-27/NGUOI_DAN/T332_NGUOI_DAN_3c29e0656669.wav`
```text
Huyền xuống nhà dưới. Bốn tiếng chuông đồng hồ báo lúc mưa phùn gió bấc. Đêm khuya sắp tàn.
```

**`T332.01`** (`NGƯỜI DẪN` · nghỉ 0,75 s · ghi chú gốc: *Đêm ấy*) -> `voice/locked-2026-12-27/NGUOI_DAN/T332.01_NGUOI_DAN_6578aa4bc33f.wav`
```text
Đời đã lại sắp hé một buổi lê minh. Quý lắc đầu hoài mà rằng. Ba đêm liền chỉ hết bia lại thuốc phiện.
```

**`T332.02`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[flat]` · ghi chú gốc: *Đêm ấy*) -> `voice/locked-2026-12-27/NGUOI_DAN/T332.02_NGUOI_DAN_2333d7be80c0.wav`
```text
[flat] Uống xong hút cho khỏi say. Rã rượu rồi lại hút để có sức thức mà nghe. Sự đời lẩn quẩn loanh quanh chạy vòng đèn cù như thế mãi.
```

**`T332.03`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[flat]` · ghi chú gốc: *Đêm ấy* · trích lời trực tiếp Quý) -> `voice/locked-2026-12-27/NGUOI_DAN/T332.03_NGUOI_DAN_b390817818d3.wav`
```text
[flat] Thôi thôi… mai thì tao xin đi.
```

**`T333`** (`NGƯỜI DẪN` · nghỉ 0,75 s · `[quietly, bitter] → [flatly]` · ghi chú gốc: *Hết yêu*) -> `voice/locked-2026-12-27/NGUOI_DAN/T333_NGUOI_DAN_ea3eb1da9f80.wav`
```text
[bitter] Tôi bỗng ác cảm bạn. Thấy quả nhiên là thằng này được ăn, được nói, lại được gói mang về. [flatly] Lần đầu gặp Huyền, bạn tôi há đã chẳng rơi lụy đó sao.
```

**`T333.01`** (`NGƯỜI DẪN` · nghỉ 0,75 s · ghi chú gốc: *Hết yêu*) -> `voice/locked-2026-12-27/NGUOI_DAN/T333.01_NGUOI_DAN_51edf366e23d.wav`
```text
Tôi hỏi, mày không phải lòng Nàng Thơ của mày nữa à? Quý bình tĩnh lắc đầu.
```

**`T334`** (`QUÝ` · nghỉ 0,75 s · `[flatly] → [icy]`) -> `voice/locked-2026-12-27/QUY/T334_QUY_38cf65b99c9e.wav`
```text
[flatly] Ừ nhỉ, sao lúc ấy tao đàn bà thế. Mà bây giờ lòng tao lại không còn thổn thức gì cả. Đến nỗi khô khan thế này? [icy] Nhưng mà nghĩ cho cùng. Con nhà tử tế mà như thế, khó thương lắm. Đĩ quá, hư quá, ai mà hình dung được.
```

**`T335`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[quietly, weary] → [flatly]` · ghi chú gốc: *Nàng Thơ*) -> `voice/locked-2026-12-27/NGUOI_DAN/T335_NGUOI_DAN_9407d596489c.wav`
```text
[weary] Tôi nhìn Quý mà bỗng thấy chán. Mới đầu đêm, hắn còn say mê Huyền như gặp được Nàng Thơ. [flatly] Giờ nghe hết chuyện đời cô, hắn lại thấy cô khó thương.
```

**`T335.01`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[thoughtful] → [low, steady]` · ghi chú gốc: *Nàng Thơ*) -> `voice/locked-2026-12-27/NGUOI_DAN/T335.01_NGUOI_DAN_805c6aa8c24d.wav`
```text
[thoughtful] Hóa ra có những người đàn ông yêu một người phụ nữ bằng tất cả những gì mình tưởng tượng về cô ấy. [steady] Đến khi gặp con người thật… họ lại trách cô không giống điều mình tưởng.
```

**`T335.02`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[quietly] → [flatly]` · ghi chú gốc: *Mũ và thơ*) -> `voice/locked-2026-12-27/NGUOI_DAN/T335.02_NGUOI_DAN_16c56e9da1e5.wav`
```text
Quý nhặt chiếc mũ rơi từ lúc nhận ra Huyền, phủi bụi rồi đội lên. Bài thơ tám khổ trong túi áo, hắn không lấy ra nữa. [flatly] Nàng Thơ đã chết… chỉ còn người đàn bà thật ngồi trong phòng này.
```

### `SC-19` — Nguyên văn · `T340–T343.15.901` [NO-HUMOR ZONE]
**Cổng ngữ cảnh 5 lớp (`voice-director`):**
- *1. Không gian & mic:* Phòng đèn dầu thấp (`T340–T343.005.01`) → mở không gian riêng tư ấm gần khi **`CHỦ KÊNH` (`Hoàng Anh 3` / `QBan3PftbJbxr3R3nEOR`, giọng thật Owner)** bước ra (`T343.10–T343.15`) → thu lại phòng nhỏ Hà Nội (`T343.15.901`).
- *2. Thể loại / Safe zone:* **`[NO-HUMOR ZONE]` TOÀN CẢNH** (cấm giọng quảng cáo/giảng đạo ở `CHỦ KÊNH`).
- *3. Tâm lý, muốn/giấu & arc:* Quý lo dị nghị; Người kể khẳng định không nhắm mắt làm ngơ; `CHỦ KÊNH` chia sẻ chuyện thật bằng sự trân trọng ấm áp.
- *4. POV / trích lời trực tiếp:* **Chuyển giọng tách bạch hoàn toàn** từ `NGƯỜI DẪN` (`1930`) sang `CHỦ KÊNH` (hiện đại, gần gũi) rồi trả lại `T343.15.901`.
- *5. Bàn giao `06`/`06b` & `stability`:* `BGM-45` trầm tiết chế **chỉ ở `T343.10–T343.15`**, gió mở `SFX-52`; target `stability=0.48` (`T343=0.54`, `T343.10–15=0.42–0.43`).
- **Diễn xuất:** Chậm, thẳng, ấm vừa đủ ở `CHỦ KÊNH` — như tâm sự một người bạn ngoài lề câu chuyện. *(Cấm lặp: CẤM tag cười, cấm giọng quảng cáo/giảng đạo ở `CHỦ KÊNH`.)*
- **Âm thanh / nhịp cảnh:** Nhạc nền rất mỏng hoặc room tone tĩnh, tách hẳn `CHỦ KÊNH` khỏi không gian 1930.

**`T340`** (`QUÝ` · nghỉ 0,55 s · `[disbelieving]`) -> `voice/locked-2026-12-27/QUY/T340_QUY_fbf675303f04.wav`
```text
[disbelieving] Chết nỗi… anh sẽ công bố tập văn này nguyên văn?
```

**`T341`** (`NGƯỜI DẪN` · nghỉ 0,55 s · `[clipped]`) -> `voice/locked-2026-12-27/NGUOI_DAN/T341_NGUOI_DAN_a0336623ae5b.wav`
```text
[clipped] Chỉ phải chữa rất ít.
```

**`T342`** (`QUÝ` · nghỉ 0,55 s · `[disbelieving]`) -> `voice/locked-2026-12-27/QUY/T342_QUY_c8aeacf73735.wav`
```text
[disbelieving] Anh cứ để nguyên những thủ đoạn tả chân nói về xác thịt? Anh nói thật hay nói đùa?
```

**`T343`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[low, steady] → [icy]` · ghi chú gốc: *Không nhắm mắt*) -> `voice/locked-2026-12-27/NGUOI_DAN/T343_NGUOI_DAN_0ce8d9e905ab.wav`
```text
[steady] Ô hay, thì cả tập văn bản này chỉ có nói xác thịt. Anh muốn tôi sửa đổi hay bỏ đứt những đoạn tả đúng sự thực? [icy] Người đàn bà hư hỏng chính chỉ là những sự thực ấy.
```

**`T343.001`** (`NGƯỜI DẪN` · nghỉ 0,85 s · ghi chú gốc: *Không nhắm mắt*) -> `voice/locked-2026-12-27/NGUOI_DAN/T343.001_NGUOI_DAN_49829759cb18.wav`
```text
Dẫu đó là những sự thực xấu xa. Những cái xấu ấy, người đời không biết. Hay làm thinh không để ý tới.
```

**`T343.002`** (`NGƯỜI DẪN` · nghỉ 0,85 s · ghi chú gốc: *Không nhắm mắt*) -> `voice/locked-2026-12-27/NGUOI_DAN/T343.002_NGUOI_DAN_25f770d5b7b6.wav`
```text
Cam tâm làm ra như ngu dốt. Và do thế di hại cho kẻ biết bao nhiêu người khác. Vì cái sự nhắm mắt làm ngơ.
```

**`T343.003`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[low, steady]` · ghi chú gốc: *Không nhắm mắt*) -> `voice/locked-2026-12-27/NGUOI_DAN/T343.003_NGUOI_DAN_30af6f03b3b6.wav`
```text
[steady] Tất nhiên là tôi phải làm cho họ không nhắm mắt nữa.
```

**`T343.005`** (`NGƯỜI DẪN` · nghỉ 1,20 s · `[thoughtful] → [curious]` · ghi chú gốc: *Hai cách nhìn*) -> `voice/locked-2026-12-27/NGUOI_DAN/T343.005_NGUOI_DAN_010ee729a340.wav`
```text
[thoughtful] Cùng nghe một câu chuyện, Quý nhìn thấy một người đàn bà hư hỏng. Còn người kể chuyện lại nhìn thấy những nguyên nhân đã đẩy cô đến bước đường ấy. [curious] Vậy còn chúng ta?
```

**`T343.005.01`** (`NGƯỜI DẪN` · nghỉ 1,20 s · `[gentle, reflective]` · ghi chú gốc: *Hai cách nhìn*) -> `voice/locked-2026-12-27/NGUOI_DAN/T343.005.01_NGUOI_DAN_b11e2a8ec01e.wav`
```text
[gentle, reflective] Liệu biết hết quá khứ của một người, có đồng nghĩa với việc đã hiểu hết con người họ?
```

**`T343.10`** (`CHỦ KÊNH` · nghỉ 1,20 s · `[warmly]` · ghi chú gốc: *Chuyện thật của tôi* · `stab=0.54`) -> `voice/locked-2026-12-27/CHU_KENH/T343.10_CHU_KENH_a1a1aceb95fb.wav`
```text
[warmly] Đến đây, tôi muốn nói một chuyện riêng. Chuyện thật của tôi, không phải chuyện trong sách. Tôi từng yêu một người phụ nữ rất giống Huyền.
```

**`T343.11`** (`CHỦ KÊNH` · nghỉ 1,20 s · `[conversational]` · ghi chú gốc: *Chuyện thật của tôi* · `stab=0.54` · phonetic TTS `Gan lỳ` → sub `Gan lì`) -> `voice/locked-2026-12-27/CHU_KENH/T343.11_CHU_KENH_e5b32920b0a2.wav`
```text
[conversational] Gan lỳ, bướng bỉnh, đã muốn điều gì thì dám lao theo đến cùng. Quá khứ của cô ấy cũng đầy bóng tối. Có những chuyện cô ấy từng làm.
```

**`T343.12`** (`CHỦ KÊNH` · nghỉ 1,20 s · `[conversational]` · ghi chú gốc: *Chuyện thật của tôi* · `stab=0.54`) -> `voice/locked-2026-12-27/CHU_KENH/T343.12_CHU_KENH_4314d85cce03.wav`
```text
[conversational] Nói thẳng ra, đủ sức thách thức cả tam quan của đại chúng. Nhưng quý vị biết điều thú vị nhất là gì không? Người phụ nữ ấy bây giờ thực sự là một chiến tướng.
```

**`T343.13`** (`CHỦ KÊNH` · nghỉ 1,20 s · `[warmly]` · ghi chú gốc: *Chuyện thật của tôi* · `stab=0.54`) -> `voice/locked-2026-12-27/CHU_KENH/T343.13_CHU_KENH_2fe49febebc1.wav`
```text
[warmly] Đánh Đông dẹp Tây, chẳng phải nói quá. Vậy nên khi nhìn Huyền, tôi không chỉ thấy một người đàn bà ngoại tình rồi sa ngã. Tôi thấy một thứ bản lĩnh rất gai góc.
```

**`T343.14`** (`CHỦ KÊNH` · nghỉ 1,20 s · `[thoughtful]` · ghi chú gốc: *Chuyện thật của tôi* · `stab=0.54`) -> `voice/locked-2026-12-27/CHU_KENH/T343.14_CHU_KENH_34a9e30aabb7.wav`
```text
[thoughtful] Nhưng sinh nhầm thời, gặp nhầm người. Rồi bị chính những lựa chọn của mình đẩy vào đường cùng. Nếu đặt Huyền vào thời nay, cho cô ấy thêm cơ hội và chút may mắn.
```

**`T343.15`** (`CHỦ KÊNH` · nghỉ 1,20 s · `[thoughtful]` · ghi chú gốc: *Chuyện thật của tôi* · `stab=0.54`) -> `voice/locked-2026-12-27/CHU_KENH/T343.15_CHU_KENH_98462ca8866e.wav`
```text
[thoughtful] Biết đâu câu chuyện đã khác… Có những con người, nếu chỉ nhìn vào quá khứ của họ… ta sẽ chẳng bao giờ hình dung nổi họ có thể đi xa đến đâu.
```

**`T343.15.901`** (`NGƯỜI DẪN` · nghỉ 0,65 s · `[low tone]` · ghi chú gốc: *CH-9 tả cảnh*) -> `voice/locked-2026-12-27/NGUOI_DAN/T343.15.901_NGUOI_DAN_f1a6bfac9002.wav`
```text
Hình ảnh ấy tan đi. Chúng tôi vẫn ở Hà Nội, trong căn phòng nhỏ ấy.
```

### `SC-20` — Bình minh · `T346–T348.01`
**Cổng ngữ cảnh 5 lớp (`voice-director`):**
- *1. Không gian & mic:* Cửa sổ mở ra bình minh Hà Nội sáng sạch (mở thoáng, dịu, không nặng bi phẫn).
- *2. Thể loại / Safe zone:* Thanh tỉnh, không năn nỉ bình luận, không hài cợt (an toàn với cả bộ lọc `NO-HUMOR` của script kiểm tự động).
- *3. Tâm lý, muốn/giấu & arc:* Người kể trả quyền phán xét lại cho khán giả, lặp lại đúng motif *đừng kết tội khi chưa đọc hết* (`T348.01` bookend `T001`).
- *4. POV / trích lời trực tiếp:* Kết mở ấm rõ ràng → chuyển sang giọng đọc ghi nguồn chuẩn xác (`T348.02`, formal archival credit).
- *5. Bàn giao `06`/`06b` & `stability`:* Chim sáng `SFX-99`, xe kéo `SFX-136`, `BGM-45` tan rồi crossfade `0,8 s` sang `Epilogue BGM-39`; target `stability=0.50` (`T346.02=0.42`, `T348.01=0.46`, `T348.02=0.68`).
- **Diễn xuất:** Thoáng, sáng, rõ chữ ở đoạn ghi nguồn cuối cùng; kết để lặng `1 s` trước thẻ kết. *(Cấm lặp: Không năn nỉ bình luận, không khép bi phẫn.)*
- **Âm thanh / nhịp cảnh:** Bình minh chim/xe kéo `SFX-99`, `BGM-45` rất nhẹ rồi tắt hẳn trước câu kết `T348.01`.

**`T346`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[measured]` · ghi chú gốc: *Bình minh*) -> `voice/locked-2026-12-27/NGUOI_DAN/T346_NGUOI_DAN_73d748f7a648.wav`
```text
[measured] Ngoài phố, trời đã hửng sáng. Tiếng xe kéo bắt đầu lăn trên mặt đường. Tiếng người gọi nhau, tiếng hàng rong và những bước chân vội vã lại đánh thức Hà Nội.
```

**`T346.01`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[thoughtful] → [low, steady]` · ghi chú gốc: *Bình minh*) -> `voice/locked-2026-12-27/NGUOI_DAN/T346.01_NGUOI_DAN_34e9ed62ce5f.wav`
```text
[thoughtful] Một đêm dài đã qua. Thành phố vẫn tiếp tục cuộc sống thường ngày, như thể chẳng có chuyện gì xảy ra. [steady] Nhưng trong căn phòng nhỏ, quyển vở của Huyền vẫn nằm đó.
```

**`T346.01.901`** (`NGƯỜI DẪN` · nghỉ 0,65 s · ghi chú gốc: *CH-9 tả cảnh*) -> `voice/locked-2026-12-27/NGUOI_DAN/T346.01.901_NGUOI_DAN_2b71bb74f8da.wav`
```text
Tôi cầm quyển vở theo. Ngoài phố, nhà đèn đỏ đã tắt đèn.
```

**`T346.02`** (`NGƯỜI DẪN` · nghỉ 0,85 s · `[gentle, reflective]` · ghi chú gốc: *Bình minh*) -> `voice/locked-2026-12-27/NGUOI_DAN/T346.02_NGUOI_DAN_5ebf36763a70.wav`
```text
[gentle, reflective] Mỏng thôi… mà chứa cả một đời người.
```

**`T347`** (`NGƯỜI DẪN` · nghỉ 1,40 s · `[thoughtful]` · ghi chú gốc: *Câu hỏi cuối*) -> `voice/locked-2026-12-27/NGUOI_DAN/T347_NGUOI_DAN_0069032d202f.wav`
```text
[thoughtful] Nghe hết chuyện Huyền, có lẽ mỗi người sẽ tìm ra một kẻ đáng trách. Người trách Huyền. Người trách Kim.
```

**`T347.01`** (`NGƯỜI DẪN` · nghỉ 1,40 s · ghi chú gốc: *Câu hỏi cuối*) -> `voice/locked-2026-12-27/NGUOI_DAN/T347.01_NGUOI_DAN_0fe16d1c8046.wav`
```text
Người căm ghét Tân. Cũng có người trách cả cha mẹ cô. Nhưng tôi muốn hỏi quý vị một điều.
```

**`T347.02`** (`NGƯỜI DẪN` · nghỉ 1,40 s · `[curious]` · ghi chú gốc: *Câu hỏi cuối*) -> `voice/locked-2026-12-27/NGUOI_DAN/T347.02_NGUOI_DAN_057dc7684cb5.wav`
```text
[curious] Nếu được quay lại một khoảnh khắc trong cuộc đời Huyền, quý vị sẽ thay đổi khoảnh khắc nào? Một câu trả lời của người mẹ? Một quyết định của người cha?
```

**`T347.03`** (`NGƯỜI DẪN` · nghỉ 1,40 s · ghi chú gốc: *Câu hỏi cuối*) -> `voice/locked-2026-12-27/NGUOI_DAN/T347.03_NGUOI_DAN_3136bc1fc62a.wav`
```text
Một hành động của Kim? Hay một lời hứa của Tân? Và nếu ngoài đời, quý vị từng đứng trước một khoảnh khắc như thế.
```

**`T347.04`** (`NGƯỜI DẪN` · nghỉ 1,40 s · `[gentle, reflective]` · ghi chú gốc: *Câu hỏi cuối*) -> `voice/locked-2026-12-27/NGUOI_DAN/T347.04_NGUOI_DAN_0ee5a57757d8.wav`
```text
[gentle, reflective] Liệu quý vị đã làm khác đi chưa?
```

**`T348`** (`NGƯỜI DẪN` · nghỉ 1,40 s · `[sober] → [warmly]` · ghi chú gốc: *Kết*) -> `voice/locked-2026-12-27/NGUOI_DAN/T348_NGUOI_DAN_4f724fd88a5e.wav`
```text
[sober] Đó là câu hỏi tôi muốn để lại. Không phải để chúng ta cùng kết tội một người đàn bà. [warmly] Mà để thử nhìn lại phần trách nhiệm của mỗi người trong một bi kịch.
```

**`T348.01`** (`NGƯỜI DẪN` · nghỉ 1,00 s · `[warmly] → [low, steady]` · ghi chú gốc: *Kết · bookend T001*) -> `voice/locked-2026-12-27/NGUOI_DAN/T348.01_NGUOI_DAN_2775c8a805d4.wav`
```text
[warmly] Viết cho tôi ở phần bình luận. Kể cả khi quý vị nghĩ lỗi có một phần của Huyền. [steady] Chỉ xin đừng kết tội khi chưa đọc hết… như cô đã dặn.
```

**`T348.02`** (`NGƯỜI DẪN` · nghỉ 1,40 s · `[measured]` · ghi chú gốc: *Ghi nguồn*) -> `voice/locked-2026-12-27/NGUOI_DAN/T348.02_NGUOI_DAN_credit.wav`
```text
[measured] Chuyển thể từ tiểu thuyết Làm đĩ của nhà văn Vũ Trọng Phụng. Từng đăng trên báo Sông Hương, bản sách Mai Lĩnh năm một chín ba chín.
```

---

## 5. Voice Quality Gate, Tiến độ gen, `Scratch A/B` & Dự toán chi phí

### 5.0. Tiến độ gen thực tế (`vibi.pro` · `eleven_v4` · `voice/locked-2026-12-27/`)
| Hạng mục | Số câu | Credits thực đo | Thời lượng VO đo thật | Trạng thái | Ghi chú |
| :--- | :---: | :---: | :---: | :---: | :--- |
| Audition `13` vai (`audition-vibi-2026-12-27/`) | 13 | 1,402 | 01:11.76 | **12/13 PASS** | `CHA HUYỀN` đổi sang `Dzung's Voice` (`6CUMYTmKhmikEDVFh7wp`) |
| **`SC-01`** (`T001–T012`) | 35 | *(gộp bên dưới)* | `213.431 s*` *(mốc `790` clip cũ)* | **🟡 Chờ gen lại `5` câu hook (`2026-12-28`)** | `T001`, `T001.01`, `T003` (`nghỉ 0,45 → 0,60 s`), `T004` giữ nguyên WAV; bỏ `1` câu dẫn cũ trước `T003`; **đã loại `4` câu meta cuối `SC-01`** (`4` WAV cũ `27.473 s` trong `voice/locked-2026-12-27/` nay không dùng, chưa xóa); giữ nghỉ `T012` `1,40 s` (timeline không cộng dồn với `[HÌNH/ÂM 4 s]` + `SC-02 [HÌNH/ÂM 4 s]`); cần gen lại `T001.01.01`, `T001.01.02`, `T002`, `T002.01`, `T004.01` (`390` ký tự) |
| **`SC-02`** (`T012.902–T025.02`) | 29 | *(tổng `SC-01+02`: **7,232** + thử `T012` `0.50`: **188**)* | `219.105 s` (`03:39.11`) | **Đã gen (`2026-12-27`)** | Đã nghe mẫu `T012` (`0.50` + `90%`) |
| **`SC-03..SC-20`** (`T025.902–T348.02`) | **721** | **94,871** *(thực trừ `123,959 → 29,088`)* | **`5,898.468 s` (`01:38:18.47`)** | **✅ Đã gen xong (`2026-12-27`)** | `576` clip `NGƯỜI DẪN` mới đã áp `atempo=0.90`; `0` lỗi, `0` file `< 10 KB` |
| **Tổng cộng `SC-01..SC-20`** | **785** (`780` sẵn / `5` chờ) | **~103,693** *(+~`390` credits cho `5` câu hook mới)* | **`6,331.004 s*` (`01:45:31.00`, mốc `790` clip cũ)** | **🟡 780/785 khớp bản mới** | `long/vi/voice/locked-2026-12-27/` + `manifest.json` + `durations.json` *(mốc `790` clip cũ; chưa ghi đè `5` WAV mới & còn `4` WAV cũ cuối `SC-01` không dùng)* |

- **Thời lượng đo thật từng cảnh (`durations.json`, VO thuần sau `NGƯỜI DẪN` `90%`):** `SC-01` `03:33.43*` *(mốc cũ trước regen `5` câu & loại `4` câu cuối)* · `SC-02` `03:39.11` · `SC-03` `03:31.49` · `SC-03.01` `02:51.06` · `SC-04` `03:50.72` · `SC-05` `04:49.37` · `SC-06` `07:22.30` · `SC-07` `04:06.52` · `SC-08` `08:02.15` · `SC-09` `04:42.11` · `SC-10` `10:53.89` · `SC-11` `10:48.85` · `SC-12` `06:44.29` · `SC-13` `11:00.09` · `SC-14` `06:09.28` · `SC-15` `05:14.19` · `SC-16` `02:02.59` · `SC-17` `01:22.67` · `SC-18` `01:34.00` · `SC-19` `01:47.69` · `SC-20` `01:25.22`. **Dự phóng cả phim** (dựa trên mốc `790` clip cũ + `558.65 s` nghỉ + `452.0 s` `95 GIỮ HÌNH` + `60.0 s` Epilogue): **`02:03:05` (`~123.1` phút, tạm tính trước khi retime `SC-01`)**.
- **Số dư `vibi.pro` còn lại:** **`29,088` credits** (`GET /v1/auth/me`). **Chờ Owner nghe kiểm `1×`** các đoạn chuyển tông, vai mới (`CHỦ KÊNH`, `NGÂN`, `GIÁO SƯ KHIÊU VŨ`), `CHA HUYỀN` (`Dzung's Voice`), `HUYỀN` (`Linh`) và câu dài/ngoại ngữ trước khi retime `06`/`06b` & build timeline.

| Kiểm mục | Công cụ / Phương pháp | Trạng thái | Ghi chú |
| :--- | :--- | :--- | :--- |
| Đồng bộ `05` ↔ `05b` | Kiểm Python `785/785` `T-ID` + `HEAD` + `§2` | **PASS có lưu ý** (`2026-12-29`) | `785/785` `T-ID`, `0` đổi speaker/pointer vs `HEAD`; `2` lệch từ cũ có sẵn từ `05_SCRIPT.md` uncommitted (`T048`, `T083.07`) |
| Hàng rào diễn xuất (`Common` + `AMN-16`) | `check_voice_acting.py --profile amn16` + kiểm Python đủ `785` câu | **WARN (`0` fail)** (`2026-12-29`) | **`608/785` (`77.5%`)**, **`126` câu đa tag (`0` `< 12` từ)**, **`43` tag duy nhất** (`14` đã test STT + `29` mới phủ `100%` `§5b`; **`[sad]=0`**, **`[sighs]=0`**). *(`13` vai thực dùng trong tập này nằm trong bảng tổng `voices.json` `19` giọng thật / `27` nhãn vai dùng cho `06b`.)* |
| Sàng STT & phát âm ngoại ngữ | Whisper local / Scribe STT sau khi gen | Chưa chạy | Ưu tiên kiểm `29` tag mới + `T099` (`ăng-tre-nê`), `T137.04`, `T161`, `T205.01`, `T230.005`, `T231`, `T248.002` |
| Nghe thật `1×` (`Voice Quality Gate`) | Tai Owner | **Pending** | Máy không thay thế tai người; chờ Owner duyệt `Scratch A/B` (`§5b`) |


### 5.0b. Cập nhật đồng bộ **`EP01_FULL` (`SC-01 → SC-03.01` + `3` câu đóng gói · `2027-01-02`)**
| Hạng mục | Số lượng | Nguồn WAV | Thời lượng VO đo thật | Ghi chú chuẩn hóa & STT |
| :--- | ---: | :--- | ---: | :--- |
| **`ep01-full-rework-2027-01-02/`** | **`74`** (`71` `T` + `3` đóng gói) | ElevenLabs native `eleven_v4` (`similarity_boost=0.78`) | **`477.134 s`** (`07:57.13`) | `78` lần gọi (`2` retry: `T004.01`, `T021.08.16`→`1.0`); **`2,995` credits delta** theo `manifest.json` (`58,957 → 61,952`; *tổng nếu gồm cả lượt thử ngoài manifest trước đó là `3,458`*); **`STT 0` lỗi thật** (`T004.01` chỉ khác cách ghi `1930`↔`một chín ba mươi`); `[-18.2, -17.8] LUFS`, `TP ≤ -1.7 dBTP` |
| **`sc01-regen-2026-12-29/`** *(tái dùng)* | **`4`** | `T009`, `T009.01`, `T009.025`, `T009.026.901` | `23.440 s` | *Bắt buộc chuẩn hóa `-18.0 LUFS` khi mix `vidkit`* |
| **`sc02-regen-2026-12-30/`** *(tái dùng)* | **`3`** | `T016`, `T020.04`, `T025.02` *(đã bỏ `T024.07`)* | `30.320 s` | *Trùng thời lượng bản `locked/NGUOI_DAN/`, khác SHA — trỏ thẳng `sc02-regen-2026-12-30/`; chuẩn hóa `-18.0 LUFS` khi mix `vidkit`* |
| **`locked-2026-12-27/`** *(tái dùng)* | **`57`** | Giữ nguyên con trỏ cũ `§4` (`SC-01`: `13`, `SC-02`: `12`, `SC-03`: `18`, `SC-03.01`: `14`) | `411.520 s` | *Bắt buộc chuẩn hóa `-18.0 LUFS` khi mix `vidkit`* |
| **Tổng `EP01_FULL` (`SC-01..SC-03.01`)** | **`135` `T` + `3` đóng gói = `138`** | `74` mới + `64` tái dùng | **`914.334 s` (`135` `T`) + `28.080 s` (`3` đóng gói) = `942.414 s` VO** | Nghỉ khóa `84.50 s` + `GIỮ HÌNH` `147.50 s` (`38` block) · **`13` mã cũ đã bỏ:** `T024.01`, `T024.03–T024.07`, `T034.02–T034.04`, `T034.04.901`, `T034.09–T034.11` · **`43` mã mới thêm** (`T005.04–07`, `T010.001–002`, `T016.01`, `T021.03–T021.08.28`, `T021.09`, `T035.02.1`, và `EP01_FULL_HOOK_NEXT`/`EP01_FULL_CTA`/`EP02_BRIDGE` ngoài `135` `T`) |

- **Quy tắc mix `vidkit` (`EP01_FULL`):** **chuẩn hóa toàn bộ `138` clip** (`74` mới + `64` tái dùng) về **`-18.0 LUFS`** trước khi ghép `BGM`/`SFX`; **không** dùng `BGM-57` (Gen Z) trong Tập 1 đầy đủ. Ghi chú chênh nhỏ từ `64` tái dùng: trên đĩa `sc02-regen-2026-12-30/` giữ **`3`** câu còn trong `05_SCRIPT.md` (`T016`, `T020.04`, `T025.02`, do `T024.07` đã cắt) và `locked-2026-12-27/` giữ **`57`** câu (`4 + 3 + 57 = 64`).

### 5b. Danh sách `Scratch A/B` phân tầng (`33` take · phủ `100%` `29/29` tag mới, `5/5` nhóm tag, `K2`, `T001` trích lời, `stability` cực trị & `atempo` A/B)

#### Tier 1 — Cốt lõi (`14` take: vai chính `K2`, `T001` trích lời, `atempo` & cực trị `stability-map`)
| # | `T-ID` | Vai | Tag & `stability` | Mục tiêu kiểm tra |
| ---: | :--- | :--- | :--- | :--- |
| 1 | `T001` | NGƯỜI DẪN | `[low, steady]` · `stab=0.44` | **Trích lời trực tiếp Huyền** qua giọng `Ngoc Ngan` + dấu `…` |
| 2 | `T005.03` | NGƯỜI DẪN | `[chuckles]` · `stab=0.42` | `laugh/reaction` + **A/B `atempo` (`0.90` vs `0.95` vs `1.00`)** |
| 3 | `T007` | NGƯỜI DẪN | `[dryly]` · `stab=0.43` | `humor/wit` + **A/B `atempo` (`0.90` vs `0.95` vs `1.00`)** |
| 4 | `T010` | HUYỀN | `[cool, poised]` · `stab=0.42` | Huyền giai đoạn cuối + tag mới `cool, poised` |
| 5 | `T031` | CHA HUYỀN | `[stern]` · `stab=0.62` | Uy quyền lạnh (`Dzung's Voice`) + `stern` |
| 6 | `T079` | LƯU | `[quietly, trembling]` · `stab=0.38` | Thay `[sad]` bằng kìm run + `quietly, trembling` |
| 7 | `T098` | NGÂN | `[excited]` · `stab=0.41` | `curiosity/energy` + vai `NGÂN` |
| 8 | `T099` | GIÁO SƯ KHIÊU VŨ | `[smooth]` → `[mischievously]` · `stab=0.49` | Vai phụ bóng bẩy + `smooth` + `ăng-tre-nê` |
| 9 | `T128` | NGƯỜI DẪN | `[softly]` → `[tender]` → `[low tone]` · **`stab=0.36` vs `0.42` A/B** | **Cận mic đỉnh `SC-07`** + kiểm cực `stability` thấp (`F-11`) + `atempo` |
| 10 | `T129` | NGƯỜI DẪN | `[low tone]` → `[softly]` → `[quietly]` · `stab=0.38` | **Neo *"Nửa trang trắng… không một chữ."*** + `quietly` + STT sạch |
| 11 | `T149` | MẸ HUYỀN | `[low tone]` · `stab=0.38` | `[NO-HUMOR ZONE]` `SC-08`, thay `[sad]` 5 từ bằng thì thầm |
| 12 | `T236` | HUYỀN | `[quietly, weary]` · `stab=0.38` | `[NO-HUMOR ZONE]` `SC-12`, thay `[sad]` quỳ xin + `quietly, weary` |
| 13 | `T343.10` | CHỦ KÊNH | `[gentle, close]` → `[thoughtful]` · `stab=0.42` | Vai `CHỦ KÊNH` (`Hoàng Anh 3` / `QBan3PftbJbxr3R3nEOR`) + `gentle, close` |
| 14 | `T348.02` | NGƯỜI DẪN | `[measured]` · **`stab=0.68` vs `0.55` A/B** | Đọc credit cuối + kiểm cực `stability` cao (`F-11`) |

#### Tier 2 — Phủ kín tag mới/mở khóa (`19` take: hoàn tất `100%` `29/29` tag ngoài danh sách 15 cũ)
| # | `T-ID` | Vai | Tag & `stability` | Mục tiêu kiểm tra |
| ---: | :--- | :--- | :--- | :--- |
| 15 | `T036` | NGƯỜI DẪN | `[brisk]` · `stab=0.52` | Tag mới `brisk` (montage tân thời `SC-03.01`) |
| 16 | `T024` | MẸ HUYỀN | `[clipped]` · `stab=0.56` | Tag mới `clipped` (cắt lời dứt khoát) |
| 17 | `T009.04` | QUÝ | `[disbelieving]` · `stab=0.42` | Tag mới `disbelieving` (sốc gặp lại) |
| 18 | `T034.08` | NGƯỜI DẪN | `[flatly]` · `stab=0.50` | Tag mới `flatly` (counterpoint phẳng) |
| 19 | `T022` | MẸ HUYỀN | `[flustered]` · `stab=0.48` | Tag mới `flustered` (lúng túng né tránh) |
| 20 | `T047` | LƯU | `[guarded]` · `stab=0.54` | Tag mới `guarded` (phòng thủ lễ giáo) |
| 21 | `T003` | QUÝ | `[hesitant]` · `stab=0.48` | Tag mới `hesitant` (ngập ngừng nhận ra) |
| 22 | `T150.005` | NGƯỜI DẪN | `[hollow]` · `stab=0.44` | Tag mới `hollow` (rỗng lặng bi kịch) |
| 23 | `T031.02` | CHA HUYỀN | `[icy]` · `stab=0.50` | Tag mới `icy` (uy hiếp lạnh) |
| 24 | `T229.01` | KIM | `[low, threatening]` · `stab=0.64` | Tag mới `low, threatening` (Kim găm lạnh) |
| 25 | `T079.03` | LƯU | `[quietly, bitter]` · `stab=0.46` | Tag mới `quietly, bitter` (uất ức kìm nén) |
| 26 | `T156` | KIM | `[smug]` · `stab=0.48` | Tag mới `smug` (Kim tự mãn khoe vợ) |
| 27 | `T004.01` | NGƯỜI DẪN | `[steady]` · `stab=0.48` | Tag mới `steady` (câu hook nền `SC-01`) |
| 28 | `T242` | NGƯỜI DẪN | `[tired, flat]` · `stab=0.54` | Tag mới `tired, flat` (mệt mỏi xó bếp) |
| 29 | `T132.01` | NGƯỜI DẪN | `[urgent]` · `stab=0.40` | Tag mới `urgent` (tin cưới ập tới) |
| 30 | `T109.02` | NGƯỜI DẪN | `[low tone]` · `stab=0.42` | Hạ từ `[whisper]` xuống `[low tone]` (tai owner `2026-12-29` — giữ thanh điệu Việt tự nhiên) |
| 31 | `T024.04` | NGƯỜI DẪN | `[wryly]` · `stab=0.48` | Tag mới `wryly` (mỉa chua nhẹ) |
| 32 | `T302` | HUYỀN | `[calm, weary]` · `stab=0.40` | Tag mới `calm, weary` (Huyền mệt nhẹ nhõm cuối phim) |
| 33 | `T001.01.01` | NGƯỜI DẪN | `[low tone]` · `stab=0.48` | Kiểm `SC-01` hook mới |

- **Kiểm thêm phát âm & liền mạch:** `T009.027–T009.030` (nối không stitching trên `vibi.pro`), `T230.005` (`Pôn Be`), `T231` (`Mô-rít Lông`). **Chưa tốn credit cho tới khi Owner duyệt.**
- **Chi phí ước tính:** bộ **`33` take `Scratch A/B`** = **`3,873` ký tự** (`3,750` ký tự trên `31/33` dòng có con trỏ `gen_elevenlabs_tts.py` dry-run + `123` ký tự của `2` dòng hook chưa gắn file `T001.01.01` & `T004.01`); `5` câu hook `SC-01` = `390` ký tự; full batch `785` câu tham chiếu ≈ `101,289` ký tự (`§5.0`). *(Thêm `2` biến thể A/B `T128` `stab=0.42` và `T348.02` `stab=0.55` nếu test cả cặp cực trị.)*

### 5c. Danh sách câu dài (`LONG-T`, `> 45` từ — `D-212`: giữ `1 T = 1 file`, nghe kiểm hụt hơi)
- Số câu `> 45` từ: **`79` câu** (dài nhất: `T039` (85w), `T077.01` (81w), `T147.01` (79w), `T050.01` (78w), `T243` (77w), `T213` (76w), `T189.02` (75w), `T215` (75w)).

---

## 5a. Đối chiếu tái dùng, Trùng `T-ID` trong `05_SCRIPT.md` & Danh sách cần gen lại (`locked-2026-12-24` → `locked-2026-12-27`)

- **⚠️ Cảnh báo lỗi gốc trong `05_SCRIPT.md` (chưa tự sửa vì bản đã khóa):** có **`11` mã `T-ID` bị trùng** (2 câu khác nhau dùng chung mã; đã tách hậu tố `_dup2` riêng trên tên file WAV ở `§4` để không ghi đè mất file; **cả `11` mã này đều bị cấm đưa vào `stability-map.json`** — đã gỡ `T242.04` để tránh áp nhầm `0.44` lên cả `NGƯỜI DẪN` lẫn `HUYỀN`, giữ scene default `SC-13 = 0.54` cho tới khi đổi tên post-lock):
  - `T212.01` (`SC-11`), `T242.01` (`SC-13`), `T242.02` (`SC-13`), `T242.03` (`SC-13`), `T242.04` (`SC-13`), `T245.01` (`SC-13`), `T247.01` (`SC-13`), `T247.02` (`SC-13`), `T247.03` (`SC-13`), `T247.04` (`SC-13`), `T247.05` (`SC-13`)
- **Không kế thừa `PASS` cũ** cho bất kỳ câu nào đổi lời, đổi vai, đổi `Voice ID` (`HUYỀN` → `Linh`, `CHA HUYỀN` → `Dzung's Voice`), hoặc đổi Audio Tag.
- **`1` câu chưa gắn tag khớp `100%` nguyên văn + cùng `Voice ID` với `locked-2026-12-24` (`T194`, `TÂN`, `42` ký tự):** khuyến nghị gen mới luôn để đồng bộ model `vibi.pro` `eleven_v4` (`785/785` câu).

- **Đợt sửa hook `SC-01` (`2026-12-28` — `5` câu cần gen lại, `390` ký tự, chờ Owner duyệt):** `T001.01.01` (`62`), `T001.01.02` (`65`), `T002` (`101`), `T002.01` (`100`), `T004.01` (`62`). Đã bỏ `1` câu dẫn thừa cũ trước `T003` và đổi nghỉ `T003` (`QUÝ`: `0,45 → 0,60 s`, giữ nguyên `T003_QUY_7fa242ea3fbf.wav`). **Đã gỡ khỏi `05`/`05b` `4` câu meta cuối `SC-01`** (`508` ký tự TTS, `3.20 s` nghỉ; `4` file WAV tương ứng trong `voice/locked-2026-12-27/` nay không dùng, **chưa xóa**, chờ Owner duyệt dọn). Giữ nghỉ `T012` tại `1,40 s` và lưu ý timeline không cộng dồn với `[HÌNH/ÂM 4 s]` cuối `SC-01` + `[HÌNH/ÂM 4 s]` đầu `SC-02`. **Không kế thừa `PASS` cũ** cho `5` câu sửa và kiểm nghe liền mạch với câu kế cận (`T001.01`, `T003`, `T004`, `T005`).
- **Bản tái đạo diễn `2026-12-29` (`Re-render` tracker — chưa gen, chưa tốn credit):** so với `HEAD`, có **`535/785` dòng `T`** thay đổi chỉ đạo diễn xuất (`[tag]` hoặc dấu `…`/`—`), **0 thay đổi từ vựng**. Gồm `5` câu hook `SC-01` chưa có WAV mới (`T001.01.01`, `T001.01.02`, `T002`, `T002.01`, `T004.01`, `390` ký tự), các câu đỉnh mới chỉnh như **`T001`** (khung trích lời Huyền), **`T009.04`** (mượt tag `<12` từ), **`T128`–`T129`** (`[softly]`/`[low tone]`/`[tender]` + nhịp thở `…`), **`T149`** (`[low tone]` thay `[sad]`), **`T241.05.05`/`T249.01`/`T332.03`** (gắn cờ trích lời trực/gián tiếp), **`T236`** (`[quietly, weary]` thay `[sad]`), **`T250.03`** (`[quietly]` + `[hollow]` thay `[sad]`), cùng các chuỗi kịch tính đã neo lại cho `vibi.pro`. **Không kế thừa `PASS` cũ** cho mọi dòng sửa; khuyến nghị chỉ gen `Scratch A/B` trước (`§5b`) rồi Owner quyết phạm vi gen lại.
- **⚠️ Kiểm tra file WAV trên đĩa (`voice/locked-2026-12-27/`):** `780/780` con trỏ trong `§4` tồn tại thật (`0` thiếu); tổng trên đĩa có `790` file → **`10` WAV không còn tham chiếu** (gồm **`5` câu cũ đã xóa khỏi kịch bản chờ Owner dọn**: `T002.02`, `T012.005`, `T012.006`, `T012.007`, `T012.01`, và `5` bản hook cũ chờ ghi đè: `T001.01.01`, `T001.01.02`, `T002`, `T002.01`, `T004.01`).
- **⚠️ Lệch từ vựng có sẵn giữa `05_SCRIPT.md` (uncommitted) và `05b` (giữ nguyên WAV khóa cũ):** `2` câu `T048` (`SC-04`: `05` ghi *"cha thứ hai của em"*, `05b` giữ *"cha em thứ hai"*) và `T083.07` (`SC-05`: `05` ghi *"Và đến đây"*, `05b` giữ *"Nói thật, đến đây"*). Chưa tự ý sửa từ trong `05b` để không lệch bản thu đã khóa — chờ Owner chốt đồng bộ.

### Phân bố Audio Tags thực dùng (`748` lượt tag trên `608/785` câu · `126` câu đa tag · `43` tag duy nhất · **`[sad]` = `0`** · **`[sighs]` = `0`**)
| Tag | Số lượt | Số câu | Tỷ lệ | Phân loại |
| :--- | ---: | ---: | ---: | :--- |
| `[quietly]` | 68 | 68 | 9.1% | *(Mới — phủ `§5b` Scratch A/B)* |
| `[dryly]` | 61 | 61 | 8.2% | *(AMN-16 verified)* |
| `[low tone]` | 49 | 49 | 6.6% | *(Mới — phủ `§5b` Scratch A/B)* |
| `[low, steady]` | 45 | 45 | 6.0% | *(Mới — phủ `§5b` Scratch A/B)* |
| `[thoughtful]` | 45 | 45 | 6.0% | *(AMN-16 verified)* |
| `[flatly]` | 45 | 45 | 6.0% | *(Mới — phủ `§5b` Scratch A/B)* |
| `[softly]` | 44 | 43 | 5.9% | *(Mới — phủ `§5b` Scratch A/B)* |
| `[measured]` | 42 | 42 | 5.6% | *(AMN-16 verified)* |
| `[wryly]` | 29 | 29 | 3.9% | *(Mới — phủ `§5b` Scratch A/B)* |
| `[sarcastic]` | 22 | 22 | 2.9% | *(AMN-16 verified)* |
| `[icy]` | 22 | 22 | 2.9% | *(Mới — phủ `§5b` Scratch A/B)* |
| `[hollow]` | 22 | 22 | 2.9% | *(Mới — phủ `§5b` Scratch A/B)* |
| `[steady]` | 21 | 21 | 2.8% | *(Mới — phủ `§5b` Scratch A/B)* |
| `[smooth]` | 20 | 20 | 2.7% | *(Mới — phủ `§5b` Scratch A/B)* |
| `[tired, flat]` | 20 | 20 | 2.7% | *(Mới — phủ `§5b` Scratch A/B)* |
| `[conversational]` | 17 | 17 | 2.3% | *(AMN-16 verified)* |
| `[sober]` | 15 | 15 | 2.0% | *(AMN-16 verified)* |
| `[warmly]` | 15 | 15 | 2.0% | *(AMN-16 verified)* |
| `[clipped]` | 13 | 13 | 1.7% | *(Mới — phủ `§5b` Scratch A/B)* |
| `[quietly, weary]` | 13 | 13 | 1.7% | *(Mới — phủ `§5b` Scratch A/B)* |
| `[guarded]` | 13 | 13 | 1.7% | *(Mới — phủ `§5b` Scratch A/B)* |
| `[hesitant]` | 12 | 12 | 1.6% | *(Mới — phủ `§5b` Scratch A/B)* |
| `[curious]` | 10 | 10 | 1.3% | *(AMN-16 verified)* |
| `[cool, poised]` | 8 | 8 | 1.1% | *(Mới — phủ `§5b` Scratch A/B)* |
| `[smug]` | 8 | 8 | 1.1% | *(Mới — phủ `§5b` Scratch A/B)* |
| `[mischievously]` | 6 | 6 | 0.8% | *(AMN-16 verified)* |
| `[brisk]` | 6 | 6 | 0.8% | *(Mới — phủ `§5b` Scratch A/B)* |
| `[quietly, bitter]` | 6 | 6 | 0.8% | *(Mới — phủ `§5b` Scratch A/B)* |
| `[low, threatening]` | 6 | 6 | 0.8% | *(Mới — phủ `§5b` Scratch A/B)* |
| `[confident]` | 5 | 5 | 0.7% | *(AMN-16 verified)* |
| `[stern]` | 5 | 5 | 0.7% | *(Mới — phủ `§5b` Scratch A/B)* |
| `[chuckles]` | 4 | 4 | 0.5% | *(AMN-16 verified)* |
| `[surprised]` | 4 | 4 | 0.5% | *(AMN-16 verified)* |
| `[disbelieving]` | 4 | 4 | 0.5% | *(Mới — phủ `§5b` Scratch A/B)* |
| `[quietly, trembling]` | 4 | 4 | 0.5% | *(Mới — phủ `§5b` Scratch A/B)* |
| `[flustered]` | 3 | 3 | 0.4% | *(Mới — phủ `§5b` Scratch A/B)* |
| `[confused]` | 3 | 3 | 0.4% | *(AMN-16 verified)* |
| `[low tone]` *(đã gộp `3` câu từ `[whisper]`)* | 52 | 47 | 7.0% | *(Mới — thay `[whisper]` mất tự nhiên tiếng Việt)* |
| `[calm, weary]` | 3 | 3 | 0.4% | *(Mới — phủ `§5b` Scratch A/B)* |
| `[excited]` | 2 | 2 | 0.3% | *(AMN-16 verified)* |
| `[urgent]` | 2 | 2 | 0.3% | *(Mới — phủ `§5b` Scratch A/B)* |
| `[gentle, close]` | 2 | 2 | 0.3% | *(Mới — phủ `§5b` Scratch A/B)* |
| `[tender]` | 1 | 1 | 0.1% | *(Mới — phủ `§5b` Scratch A/B)* |
