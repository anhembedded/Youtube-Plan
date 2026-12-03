# 05b — Hồ sơ Sản xuất Giọng đọc (Voice Production Dossier · Tiếng Anh · Bản ngắn 9:16)

- **Video:** Dao găm Tlingit (Gwálaa): Hơn cả một lưỡi dao (`tlingit-warrior-dagger-2026`)
- **Định dạng:** Bản ngắn 9:16 (`short/en`, mục tiêu `120 giây`)
- **Ngôn ngữ:** Tiếng Anh (English)
- **Ngách:** AMN-8 — Museum Object Stories (*Thử nghiệm ngoài phạm vi châu Á, `VD-02`*)
- **Ngày lập:** 2026-11-25
- **Trạng thái:** 🟢 Pass (QG-5)

---

## 1. Phương án & Cấu hình Giọng đọc (Voice Settings & Delivery)

### Phương án Giọng đọc:
- [x] Giọng đọc AI (Theo cấu hình chuẩn đã duyệt của ngách tại `CH-8` & [D-025](../../../../../../Decisions/D-025_amn8-pilot-voice-nichalia-schwartz.md); việc sinh âm thanh thực tế chỉ thực hiện sau khi Owner duyệt `HG-2`).
- [ ] Giọng đọc người thật / Owner tự thu (theo quyết định D-127).

### Thông số Kỹ thuật:
| Thông số | Giá trị cấu hình | Tác dụng cảm xúc & Phong cách |
| :--- | :--- | :--- |
| **Định danh giọng (Voice Name / Model)** | `Nichalia Schwartz` · Model **Eleven v4** (`CH-8`, `D-025`) | Giọng nữ điềm đạm, ấm áp, tự nhiên kiểu dẫn chuyện bảo tàng |
| **Tốc độ đọc mục tiêu (Speed / WPM)** | ~`0.95 – 1.0` (`~136 WPM`, `244 từ`) | Vừa phải, đủ nhịp thở cho `0–3s` hook và `0,8s` + `1,5s` khoảng lặng |
| **Sắc thái biểu cảm** | Điềm tĩnh, tò mò có chừng mực, trung thực (`CH-16`) | Tuyệt đối không kịch tính hóa kiểu trailer hay lên giọng thuyết giảng |
| **Chuẩn âm lượng xuất xưởng** | Chuẩn hóa 2 lượt `loudnorm` về **−14 LUFS**, True Peak $\le -1.0\text{ dBTP}$, `c2pa = 0` (`CH-8`, `CH-9`) | Âm thanh sạch trên loa điện thoại, không nhúng metadata C2PA của audio AI |

---

## 2. Từ điển Phiên âm & Xử lý Phát âm (Pronunciation Glossary)

Lưu ý quy tắc Eleven v4 (`SRC-153`, `CH-8`): đặt phiên âm IPA giữa hai dấu gạch chéo `/…/` nếu công cụ đọc sai, hoặc kiểm tra khi thu thử (`audio_dry_run.mp3`):

| Từ ngữ gốc trong kịch bản | Cách đọc chuẩn (Tiếng Anh phổ thông / Tlingit) | Phiên âm IPA | Ghi chú & Ngữ cảnh |
| :--- | :--- | :--- | :--- |
| **Tlingit** | `KLING-kit` *(tiếng Anh phổ thông)* · ghi chú bản địa *Lingít* `[ɬɪ̀nkɪ́t]` | `/ˈklɪŋ.kɪt/` | Tên dân tộc bản địa vùng Đông Nam Alaska; dùng bản đọc tiếng Anh phổ thông để khớp giọng dẫn tiếng Anh tự nhiên (`AX-10`), đọc rõ không nuốt âm `k` cuối. |
| **gwálaa** | `GWAH-lah` *(gần chuẩn Lingít `GWAH-ɬah`)* | `/ˈɡwɑːlɑː/` *(Lingít `[kʷʌ́.ɬàː]`)* | Tên gọi bản địa của loại dao găm Tlingit; nếu giọng AI đọc vấp âm `ɬ`, dùng dạng tiếng Anh hóa mượt `GWAH-lah` (`/ˈɡwɑːlɑː/`). |
| **Alaska** | `uh-LASS-kuh` | `/əˈlæskə/` | Bang Hoa Kỳ vùng duyên hải Tây Bắc. |
| **Cleveland** | `KLEEV-lund` | `/ˈkliːvlənd/` | Tên bảo tàng Cleveland Museum of Art. |
| **nineteen sixteen** | `NAYN-teen SIKS-teen` | `/ˌnaɪnˈtiːn ˌsɪksˈtiːn/` | Năm bảo tàng nhận hiện vật `1916` (viết bằng chữ để TTS đọc đúng nhịp năm). |
| **nineteen centimeters** | `NAYN-teen SEN-tuh-mee-terz` | `/ˌnaɪnˈtiːn ˈsɛntɪˌmiːtərz/` | Độ dài lưỡi thép `19,1 cm` (nói tròn tự nhiên `nineteen centimeters` trong thoại, giữ số lẻ `19.1 cm` trên thẻ hồ sơ `end-card`). |

---

## 3. Quy ước Điểm dừng, Nhịp thở & Chia lớp Timeline (`SRC-153`, [`GUIDE_VOICEOVER_WRITING.md` §4.3](../../../../../../Documentary-System/common/guides/GUIDE_VOICEOVER_WRITING.md))

- **Trong văn bản gửi Eleven v4 *(KHÔNG dùng SSML `<break>` và KHÔNG dùng `[pause 0.8s]`/`[pause 1.5s]` có số giây)*:**
  - Dấu phẩy `,` / gạch ngang `—`: Ngắt nhịp ngắn theo ngữ cảnh giữa các vế câu (`—` sắc hơn `,`).
  - Dấu chấm `.`: Ngắt trọn câu trần thuật.
  - Dấu ba chấm `…` / xuống dòng đôi / thẻ Audio Tag chuẩn Eleven v4 (`[short pause]`, `[long pause]`, `[pause]`, `[thoughtfully]`, `[quietly]`... trong bảng `CH-8`): Tạo nhịp chững tự nhiên trước điểm chuyển ý.
- **Khoảng lặng đo chính xác theo giây của Bản đồ khoảng lặng (`vidkit video-retime`, giữ Room Tone `-36 dBFS`):**
  - **Khoảng lặng 1 (`0.8s`, cuối `B02` ~`0:20–0:21`):** Tách và đệm chính xác `0.8s` bằng `video-retime` khớp cú lật sang mặt sau `VA-01b` (`S04`).
  - **Khoảng lặng 2 (`1.5s`, cuối `B08` ~`1:45.5–1:47.0`):** Tách và đệm chính xác `1.5s` bằng `video-retime` ngay sau câu chốt Insight trước câu hỏi mở `B09` (`S16`).
- *Lưu ý kiểm tra `audio_dry_run` (`CH-8`, `SRC-153`):* Các chữ IPA `/ˈklɪŋ.kɪt/` & `/ˈɡwɑːlɑː/` nên bọc dấu ngoặc kép `"/ˈklɪŋ.kɪt/"` nếu cần hoặc thay tạm chữ dễ đọc `KLING-kit` / `GWAH-lah` nếu model đọc vấp; nếu không dùng Audio Tag khi gen thực tế, Owner có thể gửi nguyên văn bản sạch không ngoặc vuông và để `video-retime` căn trọn 2 khoảng lặng.

---

## 4. Bản chép tạo giọng AI theo từng Beat (`RULE-05-AI-DELIVERY`)

*(Đã gỡ bỏ toàn bộ mã bằng chứng nội bộ `[F-n]`..`[U-n]` và chữ chỉ hiện trên màn hình; chỉ giữ Audio Tag/IPA chuẩn Eleven v4 và tách riêng ghi chú `video-retime` khỏi lời gửi TTS.)*

### `B01` (`0:00 – 0:09`)
> [calm, curious] Ivory, blue-green shell, and nineteen centimeters of steel. One object—pulled from two completely different worlds.

### `B02` (`0:09 – 0:21`)
> [steady, clear] This is a Tlingit "/ˈklɪŋ.kɪt/" gwálaa "/ˈɡwɑːlɑː/" from Southeast Alaska, gifted to Cleveland's museum in nineteen sixteen. [thoughtfully] Why do its two halves seem so far apart? [short pause]
- *(Ghi chú `video-retime` — KHÔNG đưa vào text TTS: giữ **Khoảng lặng 1 = `0.8s`** sau câu hỏi trước `B03`.)*

### `B03` (`0:21 – 0:34`)
> [observant] One side of the steel carries a central ridge; the back lies flat. Beside the cord-wrapped grip hangs a leather strap—the kind Tlingit "/ˈklɪŋ.kɪt/" men wore in neck sheaths.

### `B04` (`0:34 – 0:44`)
> [thoughtfully] Yet the hilt was never left plain. Every bit of carving and shell inlay sits right above where a hand would grip.

### `B05` (`0:44 – 1:05`)
> [curious, warm] A second dagger in Cleveland shows a different motif—a human face beneath what curators suggest may be a salmon. Along Alaska's southeast coast, bears and salmon were not mere ornament. In Tlingit "/ˈklɪŋ.kɪt/" culture, they link to clan crests—emblems of lineage and shared history.

### `B06` (`1:05 – 1:18`)
> [steady, informative] Earlier blades used native copper before trade brought iron and steel. As firearms reshaped conflict, Cleveland's curators note many daggers shifted toward symbols of rank.

### `B07` (`1:18 – 1:29`)
> [quietly, candid] Still, the museum stops short of claiming that for this blade. No record of its maker, clan, or owner survives before nineteen sixteen.

### `B08` (`1:29 – 1:47`)
> [thoughtfully, warm] It may have become a status symbol—we simply don't know. Yet even with the names gone, the carving still speaks for the community behind it. An object is never defined only by what its blade can do. [long pause]
- *(Ghi chú `video-retime` — KHÔNG đưa vào text TTS: giữ **Khoảng lặng 2 = `1.5s`** sau `"what its blade can do."` trước `B09`.)*

### `B09` (`1:47 – 1:57`)
> [calm, open] With an object like this, what says more—what it was made to do, or the meaning people placed on it?

*(Beat `B10` `1:57 – 2:00`: không lời thoại — thẻ hồ sơ bảo tàng `end-card` hiển thị `3 giây` trong khung chuẩn `3–4s` của `CH-9`.)*

---

## 5. Kiểm tra Bản thu Thử (Audio Dry Run Checklist)
- [ ] Đã xuất tệp âm thanh đọc thử (`audio_dry_run.mp3`) sau khi Owner duyệt `HG-2` (hoặc thử nghiệm đọc trước với Owner).
- [ ] Kiểm tra phát âm `Tlingit`, `gwálaa`, `Alaska`, `Cleveland`, `nineteen sixteen`.
- [ ] Cao độ và âm lượng giọng đọc đồng đều ở −14 LUFS, không rít âm gió (`sibilance`).
- [ ] Khớp độ dài với cửa sổ `~108s` thoại thực tế + `2,3s` khoảng lặng + `~6,7s` nhịp thở + `3s` thẻ kết = `120s`.
