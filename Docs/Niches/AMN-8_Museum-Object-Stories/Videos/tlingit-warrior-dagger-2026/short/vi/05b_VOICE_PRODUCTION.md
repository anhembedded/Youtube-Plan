# 05b — Hồ sơ Sản xuất Giọng đọc (Voice Production Dossier · Tiếng Việt · Bản ngắn 9:16 · Bản 0.3 — V3)

- **Video:** Dao găm Tlingit (Gwálaa): Hơn cả một lưỡi dao (`tlingit-warrior-dagger-2026`)
- **Định dạng:** Bản ngắn 9:16 (`short/vi`, `Profile A: Short 9:16`, mục tiêu `~122–127 giây`)
- **Ngôn ngữ:** Tiếng Việt (Vietnamese — Ngôn ngữ chuyển thể theo `D-127`, `VD-13`)
- **Ngách:** AMN-8 — Museum Object Stories (*Thử nghiệm nội bộ ngoài phạm vi châu Á, `VD-02`*)
- **Ngày lập:** 2026-11-25 (Cập nhật bản `0.3` đồng bộ `WORKFLOW_05 V3` & `03_STYLE_GUIDE.md V3`)
- **Trạng thái:** 🟡 Chờ Owner đọc to (`D-055`) & chọn phương án giọng (`HG-2`)
- **Văn bản nguồn:** [`05_SCRIPT.md`](05_SCRIPT.md) (`Bản 0.3 — V3`, `314 từ`, `316 âm tiết`, `22 câu`, `~155 âm tiết/phút`, `check_narration.py` `11/11 PASS`)

---

## 1. Phương án & Cấu hình Giọng đọc (Voice Settings & Delivery — `Profile A: Short 9:16`)

### Phương án Giọng đọc (Owner chọn trước khi tạo file âm thanh — `D-045`, `D-048`, `VD-12`):
- [ ] Giọng đọc AI tiếng Việt (Model **Eleven v4** / **Eleven v3** hoặc giọng AI đã duyệt của Owner; thử trước mẫu `20 giây` chứa `Tlingit` và `gwálaa` theo `vi-rules` §7).
- [ ] Giọng đọc người thật / Owner tự thu (theo quyết định `D-045`, `D-127`; nếu Owner tự thu thì sửa dòng ghi công trên thẻ kết `end-card` và mô tả thành giọng người thật).

### Thông số Kỹ thuật (`03_STYLE_GUIDE.md` §2.3 — `FORMAT VOICE & PACING PROFILES`):
| Thông số | Giá trị cấu hình (`Profile A: Short 9:16`) | Tác dụng cảm xúc & Phong cách |
| :--- | :--- | :--- |
| **Định danh giọng (Voice Name / Model)** | Chờ Owner chọn *(gợi ý: giọng tiếng Việt trầm ấm, trung tính trên **Eleven v4** hoặc giọng Owner tự thu)* | Giọng điềm đạm, ấm áp, trò chuyện tự nhiên kiểu người bạn thông thái chỉ tay vào hiện vật (`CH-8`, `Synthesis Rule`) |
| **Tốc độ đọc mục tiêu (Speed / WPM)** | ~`0.95 – 1.0` (`~155 âm tiết/phút`, nằm giữa khung Short `150–165 âm tiết/phút`; `314 từ` / `316 âm tiết`) | Nhịp sắc gọn giữ áp lực tò mò trên feed dọc, vẫn rõ từng thanh điệu và có độ lắng ở cú chốt `B08` |
| **Trần câu & Tương phản nhịp (`S/M/L`)** | Trần câu thực tế `23 âm tiết` ($\le 25$); `6` câu `S`, `12` câu `M`, `4` câu `L` (`0` chuỗi $> 3$ câu `M`/`L` liên tiếp) | Nghe lần đầu hiểu ngay, không bị đều nhịp gây buồn ngủ |
| **Ngân sách khoảng nghỉ (`Silence Budget`)** | **1 khoảng lặng chủ đích `1.5 s` tại đỉnh `B08`** (`S16`); nhịp lật mặt `B02` (`S04`) nối mượt `0.5–0.8 s` có `SFX-01` đỡ | Không tạo Dead Air ở nửa đầu làm người xem tưởng video bị đơ |
| **Chuẩn âm lượng & Phối nhạc ([D-156](../../../../../../Decisions/D-156_amn8-silent-end-card-and-amn13-music-level.md))** | Giọng đọc chuẩn hóa 2 lượt `loudnorm` về **−14 LUFS** (`True Peak ≤ −1.0 dBTP`); nhạc nền `bed_default_db: 6.0` (`-6 dB` dưới giọng); thẻ kết `end-card` không lời, **không SFX**, `c2pa = 0` | Nghe rõ cả giọng và nhạc nền trên loa điện thoại, thẻ kết tĩnh lặng thanh lịch |

---

## 2. Từ điển Phiên âm & Xử lý Phát âm (Pronunciation Glossary)

*Lưu ý (`vi-rules` §7): Trợ lý không nghe được âm thanh. Với giọng AI tiếng Việt, bắt buộc thử một đoạn mẫu `20 giây` có `Tlingit`, `gwálaa`, `Alaska`, `Cleveland` trước khi chạy toàn bộ kịch bản; chỉ viết lại phiên âm vào văn bản gửi TTS cho từ nào AI đọc sai, và giữ cả hai bản để so sánh.*

| Từ ngữ gốc trong kịch bản | Cách đọc chuẩn (cho Người đọc / TTS) | Phiên âm IPA | Ghi chú & Ngữ cảnh |
| :--- | :--- | :--- | :--- |
| **Tlingit** | `KLING-kít` *(phổ thông)* · ghi chú bản địa *Lingít* `[ɬɪ̀nkɪ́t]` | `/ˈklɪŋ.kɪt/` | Tên dân tộc bản địa vùng Đông Nam Alaska (`B02`, `B03`, `B05`); kiểm tra kỹ ở mẫu `20 s` xem giọng AI tiếng Việt có nuốt âm `k` cuối hoặc đọc thành `Tơ-ling-gít` gượng hay không. |
| **gwálaa** | `GWAH-la` *(gần chuẩn Lingít `GWAH-ɬah`)* | `/ˈɡwɑːlɑː/` *(Lingít `[kʷʌ́.ɬàː]`)* | Tên bản địa của loại dao găm Tlingit (`B02`); đọc mượt liền hơi, tránh ngắt thành hai từ rời. |
| **Alaska** | `A-lát-xca` / `uh-LASS-kuh` | `/əˈlæskə/` | Bang Hoa Kỳ vùng duyên hải Tây Bắc (`B02`, `B05`). |
| **Cleveland** | `Kờ-li-vơ-lần` / `KLEEV-lund` | `/ˈkliːvlənd/` | Thành phố và bảo tàng lưu giữ hiện vật tại Hoa Kỳ (`B02`, `B05`, `B06`). |
| **xăng-ti-mét** | Đọc tự nhiên ba tiếng `xăng-ti-mét` | `/saŋ˧˧ ti˧˧ mɛt˧˥/` | Viết nối gạch ngang ở `B01` cho độ dài `19 cm`. |
| **một nghìn chín trăm mười sáu** | Đọc tự nhiên `một nghìn chín trăm mười sáu` | — | Năm bảo tàng nhận hiện vật `1916` (`B07`), đọc thống nhất một kiểu trong cả bài. |
| **gia huy** | `gia huy` | — | Biểu tượng gia tộc (`B05`), đọc rõ thanh ngang, giải thích ngay trong cùng câu. |

---

## 3. Quy ước Điểm dừng, Nhịp thở & Chia lớp Timeline (`SRC-153`, [`GUIDE_VOICEOVER_WRITING.md` §4.3](../../../../../../Documentary-System/common/guides/GUIDE_VOICEOVER_WRITING.md))

- **Trong văn bản gửi Eleven v4 / v3 *(KHÔNG dùng SSML `<break>` và KHÔNG dùng `[pause 0.8s]`/`[pause 1.5s]` có số giây)*:**
  - Dấu phẩy `,` / dấu hai chấm `:` / gạch ngang `—`: Ngắt nhịp ngắn theo ngữ cảnh giữa các vế câu.
  - Dấu chấm `.`: Ngắt trọn câu trần thuật.
  - Thẻ Audio Tag chuẩn Eleven v4 (`[calm, curious]`, `[steady, clear]`, `[thoughtfully]`, `[observant]`, `[curious, warm]`, `[steady, informative]`, `[quietly, candid]`, `[calm, open]`, `[short pause]`, `[long pause]`): Điều hướng sắc thái và nhịp nghỉ tự nhiên (`strip_voice_tags.py` clean). Nếu giọng AI tiếng Việt đọc thành tiếng hoặc bị gượng khi có thẻ ngoặc vuông, Owner gỡ bỏ thẻ `[…]`, chỉ giữ văn bản sạch + dấu câu tự nhiên và tách ghép bằng `video-retime`.
- **Khoảng lặng & Nhịp thở đo theo giây (`vidkit video-retime`, giữ Room Tone `-36 dBFS`):**
  - **Nhịp thở lật mặt (`0.5–0.8 s`, cuối `B02` / `S04`):** Đỡ trực tiếp bằng `SFX-01` (`whoosh-soft`) khi lật sang mặt sau `VA-01b` để không có khoảng trống âm thanh.
  - **Khoảng lặng chủ đích duy nhất (`1.5 s`, cuối `B08` / `S16` — `Format Silence Cap`):** Tách và đệm chính xác `1.5 s` bằng `video-retime` ngay sau câu chốt `"…về một hiện vật."` trước câu hỏi mở `B09`.

---

## 4. Bản chép tạo giọng AI theo từng Beat (`RULE-05-AI-DELIVERY`)

*(Đã gỡ bỏ toàn bộ mã bằng chứng nội bộ `[F-n]`..`[U-n]` và chữ chỉ hiện trên màn hình; giữ Audio Tag chuẩn Eleven v4 và tách riêng ghi chú `video-retime` khỏi lời gửi TTS. Nếu test mẫu `20 s` cho thấy AI đọc sai `Tlingit` hoặc `gwálaa`, thay bằng bản viết phiên âm cột 2 của §2 và lưu so sánh.)*

### `B01` (`0:00 – 0:09`)
> [calm, curious] Ngà chạm khắc, vỏ trai ánh xanh — nằm ngay trên mười chín xăng-ti-mét thép. Một đầu tinh xảo, đầu kia là lưỡi thép lạnh.

### `B02` (`0:09 – 0:21`)
> [steady, clear] Đây là con dao gwálaa của người Tlingit ở Đông Nam Alaska, hiện nằm trong bảo tàng Cleveland. [thoughtfully] Vì sao hai nửa lại khác nhau đến thế? [short pause]
- *(Ghi chú `video-retime` — KHÔNG đưa vào text TTS: giữ nhịp thở lật mặt `0.5–0.8s` có `SFX-01` đỡ trước `B03`.)*

### `B03` (`0:21 – 0:35`)
> [observant] Một mặt lưỡi thép có sống nổi ở giữa, còn mặt lưng phẳng lì. Cạnh tay cầm quấn dây là quai da dài, giống kiểu dây nam giới Tlingit dùng đeo bao dao trước ngực.

### `B04` (`0:35 – 0:45`)
> [thoughtfully] Thế nhưng phần đốc dao không hề để trơn. Mọi nét chạm và mảnh vỏ trai đều nằm ngay trên chỗ tay cầm.

### `B05` (`0:45 – 1:09`)
> [curious, warm] Chiếc thứ hai ở Cleveland lại chạm mặt người bên dưới một con cá. Theo giám tuyển, đó có thể là cá hồi. Dọc bờ biển Đông Nam Alaska, gấu và cá hồi không chỉ để trang trí. Với người Tlingit, đó là gia huy: dấu ấn huyết thống và lịch sử dòng tộc.

### `B06` (`1:09 – 1:23`)
> [steady, informative] Những lưỡi dao xưa làm từ đồng tự nhiên, trước khi giao thương đưa sắt thép tới. Khi súng đạn làm thay đổi cách chiến đấu, giám tuyển ở Cleveland nhận định nhiều con dao đã đổi vai. Chúng trở thành biểu tượng địa vị.

### `B07` (`1:23 – 1:35`)
> [quietly, candid] Dù vậy, bảo tàng không khẳng định điều đó cho riêng con dao này. Trước năm một nghìn chín trăm mười sáu, không có ghi chép nào về người thợ, gia tộc hay chủ nhân của nó.

### `B08` (`1:35 – 1:54`)
> [thoughtfully, warm] Nó có thể từng là biểu tượng địa vị. Ta không thể biết chắc. Dẫu tên riêng đã thất lạc, đường chạm ấy vẫn nói thay cho cộng đồng phía sau. Công dụng của lưỡi thép chưa bao giờ kể hết câu chuyện về một hiện vật. [long pause]
- *(Ghi chú `video-retime` — KHÔNG đưa vào text TTS: giữ **Khoảng lặng chủ đích = `1.5s`** sau `"…về một hiện vật."` trước `B09`.)*

### `B09` (`1:54 – 2:04`)
> [calm, open] Với bạn, điều gì nói lên giá trị của một hiện vật: công dụng ban đầu, hay ý nghĩa con người gửi gắm?

*(Beat `B10`: không lời thoại — thẻ hồ sơ bảo tàng `end-card` hiển thị `3 giây` trong khung chuẩn `3–4 s` của `CH-9`, không gắn SFX theo [D-156](../../../../../../Decisions/D-156_amn8-silent-end-card-and-amn13-music-level.md).)*

---

## 5. Kiểm tra Bản thu Thử (Audio Dry Run Checklist)
- [ ] Owner đọc to toàn bộ [`05_SCRIPT.md`](05_SCRIPT.md) (`D-055`) để kiểm tra độ trôi tai và quyết định chọn giọng AI hay giọng người thật.
- [ ] Nếu dùng giọng AI: chạy thử đoạn mẫu `20 giây` chứa `Tlingit`, `gwálaa`, `Alaska`, `Cleveland` để kiểm phát âm trước khi sinh cả bài (`vi-rules` §7).
- [ ] Nghe lại bản thu hoàn chỉnh (`audio_dry_run.mp3`) không nhìn chữ để kiểm độ kịp hiểu và độ rõ qua loa ngoài.
- [ ] Chuẩn hóa âm lượng `−14 LUFS`, True Peak $\le -1.0\text{ dBTP}$, giữ nhạc nền `bed_default_db: 6.0` (`−6 dB` dưới giọng) và tắt SFX tại thẻ kết `end-card` ([D-156](../../../../../../Decisions/D-156_amn8-silent-end-card-and-amn13-music-level.md)).
