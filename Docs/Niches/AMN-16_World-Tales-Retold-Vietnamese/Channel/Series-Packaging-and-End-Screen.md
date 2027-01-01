# Đóng gói Series, Tập Mũi Nhọn & End Screen Chuẩn (`CH-10` · `AMN-16`)

| Trường | Giá trị |
| :--- | :--- |
| Phiên bản | 1.1 (2027-01-01: lưu trọn bộ thông số đã thắng & chủ kênh duyệt từ `EP01 / Tập 3` — `SC-03`, xem [§5](#5-thông-số-thực-chiến-đã-thắng-mốc-chuẩn-ep01--tập-3-2027-01-01)) · 1.0 (2027-01-01): Chuẩn hóa đầu/đuôi tập dài, chiến lược đăng tập mũi nhọn và End Screen tĩnh `PRO-026` cho toàn ngách `AMN-16` |
| Trạng thái | **Chính thức (Official)** — Áp dụng cho mọi series văn học / truyện kể dài của `AMN-16` (*Làm Đĩ*, *Lão Hạc*, *Chí Phèo*…) |
| Tham chiếu gốc | [Channel/README.md](README.md) (`CH-1..CH-9`) · [visual-references `BP-07`](visual-references/README.md) (bộ `5` mẫu `SCR-01..05` `v2` đã duyệt) · [PRO-026](../../../../Tasks/proposal/PRO-026.md) (ngôn ngữ chữ `FX-22` / `FX-29` thập niên 1930) · [audio-director.md](../rules/audio-director.md) · [Outro/README.md](../../../Resources/Audio/Outro/README.md) |

---

## 1. Nguyên tắc chia tập & chiến lược *Tập Mũi Nhọn*

- **Chia tập theo cảm xúc, không chia cơ học:** chủ kênh trực tiếp quyết định ranh cắt từng tập sau khi xem bản rời từng cảnh. Tiêu chí duy nhất là **đường cong cảm xúc và điểm dừng gây ức chế/tò mò đủ mạnh** — không cắt theo mốc phút tròn nếu làm đứt mạch cảm xúc.
- **Chiến lược Tập Mũi Nhọn (*Flagship / Cold-Entry Episode*):** video đăng đầu tiên của một tác phẩm có thể là **tập hay nhất, căng nhất hoặc gây ức chế nhất** — không bắt buộc phải là phần mở đầu tuyến tính. Mục tiêu của tập mũi nhọn là khiến khán giả mới **phải bấm đăng ký và tìm nghe phần còn lại ngay**.
- **Chất lượng ưu tiên hơn tiết kiệm:** không cố ép dùng bản `0` chi phí nếu một câu dẫn/hook mở đầu, câu treo cuối tập hoặc cầu nối âm nhạc mới giúp tăng rõ rệt sức hút cảm xúc. Mọi hạng mục phát sinh chi phí giọng/nhạc mới đều trình chủ kênh phê duyệt trước khi tạo.

---

## 2. Cấu trúc chuẩn một tập dài `AMN-16`

| Thứ tự | Thành phần | Thời lượng gợi ý | Quy chuẩn thẩm mỹ & âm thanh |
| :---: | :--- | :---: | :--- |
| **1** | **Cold Open / Hook** | `8–15 s` | Rơi thẳng vào xung đột đắt nhất của **chính tập đó** (hoặc lời dẫn/hook viết riêng nếu nâng chất lượng rõ rệt). **Cấm** logo intro dài `> 5 s` hoặc màn *"Ở tập trước…"* kể lể `> 30 s`. |
| **2** | **Thẻ tựa tập (`FX-29`, `style: "literary"`)** | `2.5–3.0 s` | Đúng ngôn ngữ `PRO-026`: nền đen sạch `#050505` (không 2 đường kẻ ngang letterbox, không vầng xám), **tên series / `TẬP N`** chữ `SourceSerif4-Semibold` kem ngà `#EAE1CF`, đường kẻ mảnh vàng đồng cổ `#C5A059` mờ `~45%`, **tên tập** cùng họ `SourceSerif4`; tan vào/ra êm. |
| **3** | **Bối cảnh tối giản (chỉ khi là tập giữa truyện)** | `2–6 s` | `1` dòng `FX-22` gọn hoặc `1–2` câu dẫn ngắn sắc bén giúp người xem mới nắm ngay *ai đang mắc kẹt trong chuyện gì*, không làm loãng nhịp `30 s` đầu. |
| **4** | **Thân tập (các cảnh nguyên vẹn)** | Theo nhịp cảm xúc | Giữ nguyên toàn vẹn thiết kế hình ảnh, diễn xuất giọng và `DM&E` âm thanh của từng cảnh. **Ranh nối đầu/đuôi:** cắt sạch `AMB` / `J-cut` / `BGM` của cảnh không thuộc tập đó (fade sạch `1.2–1.5 s` hoặc xuất từ stem riêng). |
| **5** | **Đoạn kết riêng (nếu là tập cuối)** | Theo tập (vd: `Epilogue 60 s`) | Giữ trọn không gian thở của câu trích/credit tác phẩm **trước** khi nối sang End Screen (tuyệt đối không đè phần tử bấm của YouTube lên câu chốt nghệ thuật). |
| **6** | **End Screen chuẩn `AMN-16` (`PRO-026`)** | **`15–20 s`** | Xem mục 3 bên dưới. |

---

## 3. Thiết kế chuẩn End Screen `AMN-16`

> **Khác biệt kênh:** `AMN-16` **chưa** có file thoại `OUTRO-nn` cố định dùng chung; **cấm** sử dụng `OUTRO-01` (thuộc `AMN-8`).

- **Mặt hình (`1920×1080`, nền đen đồng nhất `#050505`, `0` viền khung, `0` hộp màu rực):**
  - **1 câu mồi cảm xúc tĩnh ở vùng giữa-trên hoặc trên-trái (`SourceSerif4-Italic`, kem ngà `#F0ECE2`):** không nói chung chung *"Cảm ơn đã xem"*, mà **đánh thẳng vào điều người xem đang ức chế/tò mò** (vd gợi mở nghịch lý, câu hỏi chưa có đáp án).
  - **1 đường kẻ siêu mảnh vàng đồng cổ (`#C5A059`, mờ `~45%`)** giữ đúng nhận diện `PRO-026`.
  - **2 vùng trống chuẩn YouTube clickable** (bố trí thoáng, không chạm chữ):
    1. **Video tiếp theo / Tập liên quan** (dẫn thẳng sang tập kế hoặc tập mũi nhọn kế tiếp).
    2. **Nút Đăng ký kênh** hoặc **Danh sách phát trọn bộ tác phẩm**.
- **Mặt âm thanh:**
  - Kéo êm đuôi nhạc/không khí của cảnh cuối xuyên suốt `15–20 s` rồi fade-out sạch ở `2–3 s` cuối (tuyệt đối không tắt lặng đột ngột trước khi End Screen kịp hiện).
  - Khi chủ kênh muốn có **giọng kết gọi đăng ký/mời xem tiếp**, thu riêng `1–2` câu đúng tông văn học điềm tĩnh (không hô hào quảng cáo) trên nền nhạc hạ nhẹ `−10…−12 dB`.
- **An toàn chuẩn phát hành:** giữ mức âm lượng toàn tập `−14.0 LUFS`, True Peak `≤ −1.0 dBTP` trên file giao (`true_peak_db: -1.8` tại WAV limiter).

---

## 4. Quy chuẩn đóng gói xuất bản mỗi tập

- **Tiêu đề:** vừa kéo người mới chưa biết truyện (gợi xung đột / câu hỏi), vừa định danh rõ tác phẩm và vị trí tập (vd: `[Tên truyện] — [Câu/tên tập gợi tò mò] | Vũ Trọng Phụng`). Nếu đăng tập mũi nhọn trước, tránh đánh số kiểu *"Tập 4"* trần trụi làm người lạ ngại bấm — ưu tiên đặt tựa đứng độc lập và ghi rõ vị trí trong mô tả/playlist.
- **Thumbnail:** thống nhất bảng màu sơn dầu trầm Đông Dương (`BP-06`), lấy **vật chứng hoặc ánh mắt căng thẳng** làm tâm điểm; nhãn tập nhỏ thanh lịch (nếu có); tránh hình thể gợi tình để giữ phân phối sạch.
- **Danh sách phát & điều hướng:** gom mọi tập cùng tác phẩm vào `1` Playlist; `3` dòng đầu mô tả và bình luận ghim luôn dẫn link **Tập mũi nhọn / Tập tiếp theo / Trọn bộ Playlist**, kèm **chapters** theo cảnh và ngữ cảnh văn học tác phẩm.
- **Phụ đề:** kiểm tra rút gọn dòng dài cho dễ đọc trên điện thoại; không để chữ che mặt hoặc vùng nút bấm của YouTube.

---

## 5. Thông số thực chiến đã thắng (mốc chuẩn `EP01 / Tập 3`, `2027-01-01`)

> *Case study / mốc khởi điểm từ riêng **`EP01` (*Làm Đĩ*, tông châm biếm 1930s)** — không sao chép cứng sang *Lão Hạc*, *Chí Phèo* hay cổ tích khuyết danh. Đúc kết trực tiếp từ bản cuối đã `PASS` kiểm định độc lập và được chủ kênh duyệt (*"chôt,"*, *"ok. lưu lại các thông số đẵ thắng nhé"*): [`SERIES_EP01_SC03.md`](../Videos/lam-di-vu-trong-phung/long/vi/SERIES_EP01_SC03.md) · [`Publish-Pack-EP01.md`](../Videos/lam-di-vu-trong-phung/long/vi/publish/ep01/Publish-Pack-EP01.md) · commit `9190a6ee` / `5af04a01` / `2e8b51d3`.*

### 5a. Cấu trúc & Hình ảnh (`BP-08`)
- **Định dạng xuất:** `1920×1080 @ 24 fps`, H.264 `yuv420p`, **`bt709/bt709/bt709/tv`**, `crf 18`, `AAC 256k 48 kHz stereo`, phụ đề mềm `subrip vie` (`0` cue trên màn tựa & End Screen).
- **Cold Open:** `3.5–4.5 s` trích nguyên câu thoại đỉnh thật của chính tập (`0` BGM, `dip-to-black 0.25 s` chuyển sang `SCR-01`).
- **`SCR-01` (`2.8 s`):** **chủ kênh tự chọn chân dung nhân vật** sắc nét ở `1/3` trái (`0` blur, `0` phủ tối lên mặt), cụm chữ căn giữa khoảng tối nhung bên phải (tránh nền đạo cụ mờ chìm mất thần thái).
- **`SCR-02` (`RGBA`, `3.8 s`):** lớp trong suốt đặt gọn trên mặt bàn/vùng tối tiền cảnh góc trái dưới (`x=108..680, y=796..948`), né sạch mặt và đạo cụ sáng.
- **`SCR-04` *living cinema* (`20.0 s` tĩnh khóa chữ):** giữ đứng yên **`≤ 0.22 px`** toàn bộ chữ và vùng `3` thẻ YouTube Studio (**`615×345` / `Ø 294`**, cách thanh tua đáy **`144 px`**, khe giữa thẻ **`98 px`**). Chạy **`4` lớp nền động tinh tế** phía sau chữ tĩnh:
  1. Đẩy nền cực nhẹ (`1.000 → 1.018`, neo gần mắt nhân vật)
  2. Ánh đèn thở êm (`±5.5%`, `0.34 + 0.57 Hz`) **chỉ mask vào vùng đèn & gương**, `0` nhấp nháy chữ
  3. `14` hạt bụi vàng mờ thưa (`opacity ≤ 0.21`), né vùng chữ Hook
  4. Hạt film `35mm` sống mỗi frame + **`1` vệt sáng đồng quét gạch chân `XEM PHẦN TIẾP`** lúc `t = 10.5–13.0 s` (trùng nhịp CTA).

### 5b. Âm thanh, Cân nhạc & Chuyển thời đại Gen Z
- **Chuẩn master cuối (chủ kênh nghe so A/B chọn `+2.0 dB` nhạc — `v3`):** **`I = −14.0 LUFS`**, **`LRA = 5.1 LU`**, **`TP = −1.7 dBFS`**, `0` clip, limiter bus nhạc **`−1.8 dBTP`**.
- **Ngưỡng cân nhạc so với thoại (`M − D`) đã được chủ kênh chốt:**
  - Nền `M_music` tổng thể **`−29.5 LUFS`** (dày cảm xúc hơn bản cũ `−31.5 LUFS`)
  - Cảnh kể bình thường / châm biếm: **`M − D = −10…−13 dB`**
  - Đoạn nở cảm xúc cao trào: tới **`−6.0 dB`** (nghe rõ không lấn lời — kiểm lại bằng tai trên loa điện thoại từng tập)
  - Dưới VO ngắn của End Screen `SCR-04`: **`M − D = −15…−16 dB`**
- **Dâng nhạc thủ công `Cách C` tại khoảng trống lời:** `SCR-01` dâng rõ (`~−24.7 LUFS`), `SCR-04` nghỉ `1.0 s` giữa Hook/CTA dâng `~−27.6 LUFS`, đuôi cuối `1.0 s` dâng `~−25.9 LUFS` rồi hạ mượt về im lặng.
- **Công thức chuyển thời đại `1930s → Gen Z → 1930s`:**
  - Cắt khỏi nhạc 1930s → **nghỉ `~0.48 s`** → chạy **`BGM-57`** (*Modern Gen-Z Scroll Satire*, `102 BPM`, `0` vocal, cắt đoạn tự resolve cuối `35–41 s`) → **nghỉ rửa tai `~0.54 s`** → vào nhạc bi thương 1930s (`BGM-47`) → **nghỉ `~0.41 s`** → `SCR-04` lạnh (`BGM-49`).
- **Thông số tạo giọng nối/kết `eleven_v4` (gói `creator`):** dùng `output_format=mp3_44100_192` *(do `pcm_44100` yêu cầu gói Pro+)* → convert local `44.1 kHz` mono `pcm_s16le` WAV, `stability=0.50`, `similarity_boost=0.78`, `tempo=1.0`, chuẩn hóa `−18.0 LUFS / TP ≤ −1.7 dBTP`, đối chiếu STT `scribe_v2` `100%`.

### 5c. Thumbnail & Đóng gói YouTube (`1920×1080`, `Test & Compare`)
- **Thông số file:** `1920×1080` JPEG (`q=94`, `4:4:4`, `sRGB`, `< 0.85 MiB`/tấm), đọc rõ ở **`320×180`** lẫn **`160×90 px`**.
- **Bố cục chuẩn:** chân dung đặt đường **`1/3` phải** (`0` cắt mặt, `0` phủ tối lên mặt); góc dưới phải **`x=1620..1920, y=870..1080` sạch 100%** (né hộp thời lượng `4:40` YouTube — cấm đặt logo tròn ở góc này).
- **Cụm nhãn góc trên trái:** `[VĂN VỞ NỔI LOẠN]` (thẻ đỏ bo tròn) cách `14 px` sang **`[TẬP N]`** (nền tối `#181210`, viền vàng đồng `#C5A059`, cùng chiều cao).
- **Chữ hook `2` dòng đỏ san hô `#F46652`:** **bám thẳng xung đột của chính tập đó**, không lặp từ với tựa kem lớn, không dùng câu hỏi chung chung của cả bộ truyện (mẫu thắng: `LÀM ĐĨ` / `CHỈ VÌ MẶC QUẦN TRẮNG?` và bản an toàn `QUẦN TRẮNG` / `MÀ BỊ CHỬI MẤT NẾT?`).
- **Chiến thuật `3` ô `Test & Compare`:** (1) bản nguyên tác mạnh, (2) bản 100% an toàn đề xuất/quảng cáo, (3) bản che ký tự (`Đ*`) để đo CTR & impressions thật.
- **Đánh số tập:** ưu tiên giữ nhất quán mạch truyện; **chủ kênh có thể cố ý đăng trước tập gắt gắn số `TẬP 3`** để khơi gợi thảo luận hỏi *“Tập 1, 2 đâu?”*, luôn kèm bình luận ghim trả lời duyên dáng.
